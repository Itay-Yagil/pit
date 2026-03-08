import hashlib

class Entry:
    def __init__(self, object_type, object_hash, filename):
        self._object_type = object_type
        self._object_hash = object_hash
        self._filename = filename
        self._hash = self._create_hash()

    def _create_hash(self):
        hashed_value = str(self._object_type) + self._object_hash + self._filename
        hash = hashlib.sha1(hashed_value.encode())
        return hash.hexdigest()
    
    def get_hash(self):
        return self._hash
    
    def get_filename(self):
        return self._filename