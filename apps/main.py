from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import shutil
import uuid
from .converter import convert_video_to_resolutions
import time

app = FastAPI()

@app.post("/convert/")
async def convert(file: UploadFile = File(...)):
    start_time = time.perf_counter()

    # Save uploaded file
    upload_dir = Path("uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)

    input_path = upload_dir / f"{uuid.uuid4()}.mp4"
    with open(input_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    output_dir = Path("outputs") / input_path.stem
    # resolutions = [(1920, 1080), (1280, 720), (854, 480)]
    # resolutions = [(1280, 720), (854, 480)]
    resolutions = [(1280, 720), (854, 480), (360, 240)]

    try:
        outputs = await convert_video_to_resolutions(input_path, output_dir, resolutions)
        end_time = time.perf_counter()
        execution_time_ms = round((end_time - start_time) * 1000, 2)
        return {
            "message": "Video converted successfully.",
            "files": [str(output_dir / name) for name in outputs],
            "execution_time_ms": execution_time_ms

        }
    except Exception as e:
        return {"error": str(e)}
