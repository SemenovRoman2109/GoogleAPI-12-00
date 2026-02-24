from .config import service_drive

def get_files():
    results = (
        service_drive.files()
        .list(pageSize=10, fields="nextPageToken, files(id, name)")
        .execute()
    )
    items = results.get("files", [])
    print(items)
