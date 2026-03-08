from pit.code.objects.blob import Blob

def create_blob(path):
    blob_obj = None
    with open(path, "r") as f:
        blob_obj = Blob(f.read())
    return blob_obj