from abc import ABC, abstractmethod

class Command(ABC):
    @classmethod
    @abstractmethod
    def run(cls, command_line):
        pass