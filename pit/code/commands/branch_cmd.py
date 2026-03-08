import os
import pit.code.file_helpers
from pit.code.heads.branch_head import BranchHead

def branch_cmd(new_branch):
    if new_branch in os.listdir(".pit/refs/heads"):
        raise FileExistsError
    
    staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
    current_branch = staged_head.get_branch_name()
    branch_head = pit.code.file_helpers.get_object(f".pit/refs/heads/{current_branch}")
    last_commit_hash = branch_head.get_last_commit()

    new_branch_head = BranchHead(new_branch, last_commit_hash)
    pit.code.file_helpers.flush_object(new_branch_head, f".pit/refs/heads/{new_branch}")