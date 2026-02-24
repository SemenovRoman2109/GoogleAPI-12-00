from .config import service_drive

def create_folder(name):
    folder_metadata = {
        'name': name,
        'mimeType': 'application/vnd.google-apps.folder'
    }
    folder = service_drive.files().create(body=folder_metadata, fields='id').execute()