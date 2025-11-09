import os
from PIL import ImageGrab

def take_screenshot():
    # Ensure temp directory exists
    os.makedirs("./temp", exist_ok=True)
    
    # Save screenshot with a temporary name
    screenshot_path = "./temp/screenshot.png"
    screenshot = ImageGrab.grab()
    screenshot.save(screenshot_path)
    
    return screenshot_path