import functools
from collections import Counter

from Solution import Solution


class SolutionQ1(Solution):
    def get_counter_of_input(self):
        nums = [int(x) for x in self.get_lines()]
        count = Counter(nums)
        return count

    def solve_part_one(self):
        count = self.get_counter_of_input()
        top = [x for x, _ in count.most_common(3)]
        return functools.reduce(lambda x, y: x * y, top)

    def solve_part_two(self):
        count = self.get_counter_of_input()
        top = [x for x, _ in count.most_common(len(count))[-3:]]
        return functools.reduce(lambda x, y: x * y, top)


solution = SolutionQ1()
print(solution.solve_part_one())
print(solution.solve_part_two())
