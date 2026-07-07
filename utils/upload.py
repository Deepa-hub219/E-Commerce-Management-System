import os
import shutil

from fastapi import UploadFile

UPLOAD_FOLDER = "uploads/products"

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True,
)


def save_image(file: UploadFile):

    if file.filename is None:
        raise ValueError("Uploaded file must include a filename")

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename,
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer,
        )

    return {
        "image_name": file.filename,
        "image_path": file_path,
    }