from pydantic import BaseModel
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
import os
import shutil

app = FastAPI()

# Step1: Ensure folder exists
UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Step2: Static files setup
# URL = http://127.0.1:8000/files/<filename>
app.mount("/files", StaticFiles(directory=UPLOAD_FOLDER), name="files")

# Step3 upload file endpoint
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_location = os.path.join(UPLOAD_FOLDER, file.filename)

    if os.path.exists(file_location):
        raise HTTPException(status_code=400, detail="File already exists")
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file provided")
    
    with open(file_location, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "file_url": f"/files/{file.filename}"
        }

# Step4: Get Files endpoint
@app.get("/files/{filename}")
async def get_files(filename: str):
    file_path = os.path.join(UPLOAD_FOLDER, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return {"file": filename, "file_url": f"/files/{filename}"}

# Health check endpoint
@app.get("/")
async def health_check():
    return {"status": "healthy"}
# Run the application using: uvicorn main:app --reload
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)