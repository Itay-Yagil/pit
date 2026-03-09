import os
import pit.code.heads.branch_head, pit.code.heads.staged_head
import pit.config
from pit.code.commands.command import Command

class InitCommand(Command):
    @classmethod
    def run(cls, command_line):
        if os.path.exists("./.pit"):
            raise FileExistsError
        cls.create_directory_structure()
        cls.initialize_branch()

    @classmethod
    def create_directory_structure(cls):
        os.mkdir(".pit")
        os.mkdir(".pit/objects")
        os.mkdir(".pit/refs")
        os.mkdir(".pit/refs/heads")

    @classmethod
    def initialize_branch(cls):
        default_branch = pit.code.heads.branch_head.BranchHead(pit.config.DEFAULT_MAIN_BRANCH_NAME, None)
        current_branch = pit.code.heads.staged_head.StagedHead(pit.config.DEFAULT_MAIN_BRANCH_NAME)
        default_branch.flush()
        current_branch.flush()