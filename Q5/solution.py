import functools
from collections import deque
from enum import Enum, auto

from Solution import Solution


class Op(Enum):
    BKSP = auto()
    REPLACE = auto()
    MULT = auto()
    APPEND = auto()
    OCT = auto()
    DIV = auto()


class SolutionQ5(Solution):
    def bksp(self, num):
        return num // 10

    def replace(self, num, old, new):
        if num == 0:
            if old == 0:
                return new
            else:
                return 0

        result = 0
        factor = 0
        while num > 0:
            last_digit = num % 10
            if last_digit == old:
                result += new * 10**factor
            else:
                result += last_digit * 10**factor
            factor += 1
            num //= 10

        return result

    def mult(self, num, factor):
        return num * factor

    def div(self, num, factor):
        return num // factor

    def append(self, num, digit):
        return num * 10 + digit

    def oct(self, num):
        return int(oct(num)[2:])

    def parse(self, operator):
        if operator == "bksp":
            return (Op.BKSP,)
        elif operator[0] == "*":
            return (Op.MULT, int(operator[1:]))
        elif operator[0] == "/":
            return (Op.DIV, int(operator[1:]))
        elif operator.isnumeric():
            return (Op.APPEND, int(operator))
        elif operator == "oct":
            return (Op.OCT,)
        elif "->" in operator:
            return (Op.REPLACE, int(operator[0]), int(operator[3]))

    def dispatch(self, num, operator):
        op, *args = operator
        match op:
            case Op.BKSP:
                return self.bksp(num, *args)
            case Op.REPLACE:
                return self.replace(num, *args)
            case Op.MULT:
                return self.mult(num, *args)
            case Op.APPEND:
                return self.append(num, *args)
            case Op.OCT:
                return self.oct(num, *args)
            case Op.DIV:
                return self.div(num, *args)

    def setup(self):
        buttons = self.get_lines()
        buttons = buttons[0].split(" ")
        buttons = [self.parse(button[1:-1]) for button in buttons]
        seen = set()
        bfs = deque()
        seen.add(0)
        bfs.append(0)
        return buttons, bfs, seen

    def solve_part_one(self):
        buttons, bfs, seen = self.setup()
        for _ in range(3):
            size = len(bfs)
            for _ in range(size):
                cur = bfs.popleft()
                for button in buttons:
                    if (new_num := self.dispatch(cur, button)) not in seen:
                        seen.add(new_num)
                        bfs.append(new_num)
        return functools.reduce(lambda x, y: x + y, list(seen))

    def solve_part_two(self):
        buttons, bfs, seen = self.setup()
        while bfs:
            cur = bfs.popleft()
            for button in buttons:
                new_num = self.dispatch(cur, button)
                if new_num not in seen and new_num <= 9999:  # type: ignore
                    seen.add(new_num)
                    bfs.append(new_num)
        return functools.reduce(lambda x, y: x + y, list(seen))


solution = SolutionQ5()
print(solution.solve_part_one())
print(solution.solve_part_two())
