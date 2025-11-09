# SerenMind: Detector Fake News


# Correr el programa
1. Crear un archivo `.env` con los siguientes datos
```
GROQ_API_KEY=
ELEVEN_LABS_API_KEY=
PINECONE_API_KEY=
PINECONE_INDEX_NAME=
SERP_API_KEY=
```

2. Instalar todo
```sh
pip install -r requirements.txt
```

3. Correr el backend
```
uvicorn api:app --reload
```

## Consideraciones
Quizas es necesario crear un directorio `temp` en la raiz del programa