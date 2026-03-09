import os
import pit.code.file_helpers
from pit.code.commands.command import Command

class CheckoutCommand(Command):
    @classmethod
    def run(cls, command_line):
        if len(command_line.split()) > 1:
            cls.switch_branch(command_line[1])

    @classmethod
    def switch_branch(cls, branch):
        if branch not in os.listdir(".pit/refs/heads"):
            raise FileNotFoundError
        staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
        staged_head.set_branch_name(branch)
        pit.code.file_helpers.flush_object(staged_head, ".pit/HEAD")