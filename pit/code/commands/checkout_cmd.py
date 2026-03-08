import os
import pit.code.file_helpers

def checkout_cmd(branch):
    if branch not in os.listdir(".pit/refs/heads"):
        raise FileNotFoundError
    staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
    staged_head.set_branch_name(branch)
    pit.code.file_helpers.flush_object(staged_head, ".pit/HEAD")