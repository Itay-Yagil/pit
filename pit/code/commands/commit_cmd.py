import os
import pit.code.file_helpers
import pit.code.objects.objects_helpers
from pit.code.objects.commit import Commit
from pit.code.objects.tree import Tree
from pit.code.commands.command import Command

class CommitCommand(Command):
    @classmethod
    def run(cls, command_line):
        cls.create_commit()

    @classmethod
    def create_commit(cls):
        staged_head = pit.code.file_helpers.get_object(".pit/HEAD")
        current_branch_head = pit.code.file_helpers.get_object(f".pit/refs/heads/{staged_head.get_branch_name()}")
        new_commit = Commit(current_branch_head.get_last_commit(), cls.get_entries("."))
        current_branch_head.set_last_commit(new_commit.get_hash())

        new_commit.flush()
        current_branch_head.flush()

    @classmethod
    def create_entries_tree(cls, path):
        if not os.path.isdir(path):
            raise FileNotFoundError

        entries = []
        for dir_entry in os.listdir(path):
            dir_entry_path = os.path.join(path, dir_entry)
            if dir_entry == ".pit" or dir_entry == "pit" or dir_entry == "main.py":
                continue
            elif os.path.isdir(dir_entry_path):
                tree_obj = Tree(cls.get_entries(dir_entry_path))
                entries.append(tree_obj.get_entry(dir_entry))
            elif os.path.isfile(dir_entry_path):
                blob_obj = pit.code.objects.objects_helpers.create_blob(dir_entry_path)
                entries.append(blob_obj.get_entry(dir_entry))
        return entries