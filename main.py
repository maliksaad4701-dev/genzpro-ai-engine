from fastapi import FastAPI, File, UploadFile
from fastapi.responses import Response
from rembg import remove
from PIL import Image
import io

app = FastAPI(title="Gen-z Pro AI Engine")

@app.post("/remove-bg")
async def remove_background(file: UploadFile = File(...)):
    try:
        # 1. Jo image software ne bheji hai usay read karein
        image_data = await file.read()
        input_image = Image.open(io.BytesIO(image_data))
        
        # 2. AI model (rembg) ke zariye background hatayein
        output_image = remove(input_image)
        
        # 3. Clean image ko wapas bhejney ke liye tayar karein
        img_byte_arr = io.BytesIO()
        output_image.save(img_byte_arr, format='PNG')
        img_byte_arr = img_byte_arr.getvalue()
        
        # 4. Image wapas software ko bhej dein
        return Response(content=img_byte_arr, media_type="image/png")
        
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
def home():
    return {"message": "AI Engine is running!"}