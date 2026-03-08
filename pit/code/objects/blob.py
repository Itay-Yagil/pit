import hashlib
from pit.code.objects.object import Object

class Blob(Object):
    def __init__(self, data):
        self._data = data
        self._hash = self._create_hash()

    def _create_hash(self):
        hash_object = hashlib.sha1(self._data.encode())
        return hash_object.hexdigest()
    
    def get_data(self):
        return self._data