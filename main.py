from modules import *

if __name__ == "__main__":
    create_folder("TESTFOLDER")
    get_table("", "List!A1:B2")
    get_files()
    doc_id = create_document("TESTDOCUMENT")
    update_document(doc_id, "Hello")
    download_file("", "icon.jpeg")
