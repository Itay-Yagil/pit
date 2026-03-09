import os
from colorama import Fore
import pit.code.file_helpers
from pit.code.heads.branch_head import BranchHead
from pit.code.commands.command import Command

class BranchCommand(Command):
    @classmethod
    def run(cls, command_line):
        if len(command_line.split()) > 1:
            cls.create_name_branch(command_line[1])
        else:
            cls.print_branches()
    
    @classmethod
    def parse_args(cls, command_line):
        pass

    @classmethod
    def create_name_branch(cls, new_branch):
        if new_branch in os.listdir(".pit/refs/heads"):
            raise FileExistsError

        staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
        current_branch = staged_head.get_branch_name()
        branch_head = pit.code.file_helpers.get_object(f".pit/refs/heads/{current_branch}")
        last_commit_hash = branch_head.get_last_commit()

        new_branch_head = BranchHead(new_branch, last_commit_hash)
        pit.code.file_helpers.flush_object(new_branch_head, f".pit/refs/heads/{new_branch}")

    @classmethod
    def print_branches(cls):
        branches = os.listdir(".pit/refs/heads")
        staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
        current_branch = staged_head.get_branch_name()
        for branch in branches:
            if branch == current_branch:
                print(f"{Fore.GREEN}{branch}{Fore.WHITE}")
            else:
                print(f"{Fore.RED}{branch}{Fore.WHITE}")