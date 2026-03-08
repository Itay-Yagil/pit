from pit.code.objects.object import Object
import hashlib

class Commit(Object):
    def __init__(self, previous_commit_hash, entries):
        self._previous_commit_hash = previous_commit_hash
        self._entries = entries
        self._hash = self._create_hash()

    def _create_hash(self):
        previous_commit_hash = "" 
        if self._previous_commit_hash is not None:
            previous_commit_hash = self._previous_commit_hash
        hashed_value = previous_commit_hash + "".join([entry.get_hash() for entry in self._entries])
        hash = hashlib.sha1(hashed_value.encode())
        return hash.hexdigest()