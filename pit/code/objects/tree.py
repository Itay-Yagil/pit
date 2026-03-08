import hashlib
from pit.code.objects.object import Object

class Tree(Object):
    def __init__(self, entries):
        self._entries = entries
        self._hash = self._create_hash()

    def _create_hash(self):
        hashed_value = "".join([entry.get_hash() for entry in self._entries])
        hash = hashlib.sha1(hashed_value.encode())
        return hash.hexdigest()