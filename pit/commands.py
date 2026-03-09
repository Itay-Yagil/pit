from pit.code.commands.branch_cmd import BranchCommand
from pit.code.commands.checkout_cmd import CheckoutCommand
from pit.code.commands.commit_cmd import CommitCommand
from pit.code.commands.init_cmd import InitCommand

COMMAND_DICT = {
    "branch" : BranchCommand,
    "checkout" : CheckoutCommand,
    "commit" : CommitCommand,
    "init" : InitCommand,
}