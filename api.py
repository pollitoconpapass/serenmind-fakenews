import os
import io
import tempfile
import aiofiles
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
from utils.ai.services.stt import stt
from utils.ai.services.tts import tts
from utils.ai.services.llm import llm_assistant, is_screen_related_query
from utils.ai.services.vision import analyze_image
from utils.web.crawler import crawl_webpages, get_web_urls
from utils.ai.vector.pinecone_connect import add_text_to_index, retrieve_context
from utils.screen.manage_screen import take_screenshot

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def hello():
    return {"message": "Hello World"}


@app.post("/transcribe") 
async def transcribe_audio(file: UploadFile = File(...)):
    try:
        content = await file.read()
        suffix = os.path.splitext(file.filename)[1] if file.filename else '.mp3'
        temp_file_path = os.path.join(tempfile.gettempdir(), f"temp{suffix}")

        async with aiofiles.open(temp_file_path, 'wb') as temp_file:
            await temp_file.write(content)
            temp_file_path = temp_file.name

        try:
            transcription = stt(temp_file_path)
            return {"transcription": transcription}
        finally:
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error transcribing audio: {str(e)}")
    

@app.post("/analyze-screen")
async def analyze_screen():
    try:
        screenshot_path = take_screenshot()
        analysis = analyze_image(screenshot_path)
        
        if os.path.exists(screenshot_path):
            os.remove(screenshot_path)
            
        return {"analysis": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing screen: {str(e)}")



@app.post("/verify-info")
async def verify_info(data: dict):
    query = data["query"]

    if is_screen_related_query(query):
        try:
            screenshot_path = take_screenshot()
            screen_analysis = analyze_image(screenshot_path)
            
            if os.path.exists(screenshot_path):
                os.remove(screenshot_path)
                
            query = screen_analysis
            
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error analyzing screen: {str(e)}")

    print(f"=== FINAL QUERY: {query} ===")
    web_urls = get_web_urls(query)
    results = await crawl_webpages(web_urls, query)
    add_text_to_index(results)
    context_results = retrieve_context(query)
    formatted_context = "\n".join([f"{result['url']}\n{result['text']}" for result in context_results])

    llm_response = llm_assistant(query, context=formatted_context)
    return {"response": llm_response}


@app.post("/generate-speech")
def generate_tts(data: dict):
    text = data["text"]
    audio_bytes = tts(text)

    return StreamingResponse(
        io.BytesIO(audio_bytes),
        media_type="audio/mpeg"
    )