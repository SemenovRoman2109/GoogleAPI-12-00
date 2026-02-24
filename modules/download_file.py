import io
from googleapiclient.http import MediaIoBaseDownload
from .config import service_drive

def download_file(file_id, path):
    file = io.FileIO(file = path, mode="w")
    request = service_drive.files().export_media(
        fileId=file_id, mimeType="image/jpeg"
    ) 
    downloader = MediaIoBaseDownload(file, request)
    done = False
    while done is False:
      status, done = downloader.next_chunk() 