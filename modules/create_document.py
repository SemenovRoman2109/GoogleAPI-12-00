from .config import service_doc

def create_document(title):
    body = {
        'title': title
    }
    doc = service_doc.documents().create(body=body).execute()
    return doc.get("documentId")
