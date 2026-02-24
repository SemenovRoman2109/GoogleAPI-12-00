from .config import service_doc

def update_document(document_id, text):
    requests = [
        {
            "insertText": {
                "location": {
                    "index": 1
                },
                "text": text
            }
        }
    ]

    result = service_doc.documents().batchUpdate(
        documentId=document_id,
        body={"requests": requests}
    ).execute()

    return result 