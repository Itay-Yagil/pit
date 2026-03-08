import os
import pit.code.heads.branch_head, pit.code.heads.staged_head
import pit.config

def init_cmd(): 
    if os.path.exists("./.pit"):
        raise FileExistsError
    create_directory_structure()
    initialize_branch()


def create_directory_structure():
    os.mkdir(".pit")
    os.mkdir(".pit/objects")
    os.mkdir(".pit/refs")
    os.mkdir(".pit/refs/heads")


def initialize_branch():
    default_branch = pit.code.heads.branch_head.BranchHead(pit.config.DEFAULT_MAIN_BRANCH_NAME, None)
    current_branch = pit.code.heads.staged_head.StagedHead(pit.config.DEFAULT_MAIN_BRANCH_NAME)
    default_branch.flush()
    current_branch.flush()