import pit.code.file_helpers

class StagedHead:
    def __init__(self, branch_name):
        self._branch_name = branch_name
        self._staged_entries = []
    
    def get_branch_name(self):
        return self._branch_name
    
    def set_branch_name(self, branch_name):
        self._branch_name = branch_name

    def flush(self):
        return pit.code.file_helpers.flush_object(self, f".pit/HEAD")

    def add_entry(self, entry):
        self._staged_entries.append(entry)