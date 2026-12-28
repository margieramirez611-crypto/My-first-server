from fastapi import FastAPI

app = FastAPI()

from fastapi import FastAPI, Response
import qrcode
import io

app = FastAPI()

@app.get("/")
def home():
    return {
        "status": "online",
        "service": "Instant QR Code API",
        "usage": "Visit /qr?data=https://google.com to generate a QR code image"
    }

@app.get("/qr")
def make_qr(data: str = "https://google.com", size: int = 10):
    qr = qrcode.QRCode(box_size=size, border=2)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return Response(content=buffer.getvalue(), media_type="image/png")

@app.get("/")
def read_root():
    return {"Hello": "World"}
