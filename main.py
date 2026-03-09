from pit.commands import COMMAND_DICT
import sys


command_line = " ".join(sys.argv)
if len(sys.argv) < 2:
    raise Exception
COMMAND_DICT[sys.argv[1]].run(command_line)