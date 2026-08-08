from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.database import Database
from fastapi.responses import StreamingResponse
from core.shared_camera import camera

# import cv2

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

def generate_frames():

    while True:

        frame = camera.get_jpeg()

        if frame is None:
            continue

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


@app.get("/")
def home():

    return {
        "project": "AI Vision",
        "status": "Running"
    }


@app.get("/latest")
def latest():

    db = Database()

    db.connect()

    data = db.latest()

    db.disconnect()

    return data

@app.get("/video")
def video():

    return StreamingResponse(

        generate_frames(),

        media_type="multipart/x-mixed-replace; boundary=frame"

    )