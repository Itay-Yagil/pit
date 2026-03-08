import pit.code.file_helpers

class BranchHead:
    def __init__(self, branch_name, last_commit_hash):
        self._branch_name = branch_name
        self._last_commit_hash = last_commit_hash
    
    def get_branch_name(self):
        return self._branch_name
    
    def get_last_commit(self):
        return self._last_commit_hash
    
    def set_last_commit(self, commit_hash):
        self._last_commit_hash = commit_hash

    def flush(self):
        return pit.code.file_helpers.flush_object(self, f".pit/refs/heads/{self.get_branch_name()}")