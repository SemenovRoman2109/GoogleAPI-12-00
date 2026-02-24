from googleapiclient.http import MediaFileUpload
from .config import service_drive

def upload_file(filename):
    file_metadata = {"name": filename}
    media = MediaFileUpload(filename, mimetype="image/jpeg")
    file = (
        service_drive.files()
        .create(body=file_metadata, media_body=media, fields="id")
        .execute()
    )