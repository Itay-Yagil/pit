from abc import ABC, abstractmethod
import os
from pit.code.objects.entry import Entry
import pit.code.file_helpers

class Object(ABC):
    @abstractmethod
    def _create_hash(self):
        pass
    
    def get_hash(self):
        return self._hash

    # Don't flush if file exists
    def flush(self):
        if os.path.exists(f"./.pit/objects/{self.get_hash()}"):
            return False
        return pit.code.file_helpers.flush_object(self, f"./.pit/objects/{self.get_hash()}")
    
    def get_entry(self, filename):
        self.flush()
        return Entry(type(self), self.get_hash(), filename)