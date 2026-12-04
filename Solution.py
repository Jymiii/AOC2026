import inspect
from abc import ABC, abstractmethod
from pathlib import Path


class Solution(ABC):
    @abstractmethod
    def solve_part_one(self): ...

    @abstractmethod
    def solve_part_two(self): ...

    def get_lines(self):
        input_path = Path(inspect.getfile(type(self))).with_name("input.txt")
        return [line.strip() for line in input_path.read_text().splitlines()]
