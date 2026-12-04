from Solution import Solution

indices = {val: idx for idx, val in enumerate("roygbv")}


class SolutionQ2(Solution):
    def get_input_command(self):
        return self.get_lines()[0]

    def get_distance_for_cmd(self, cmd):
        cur_idx = 0
        dist = 0
        for step in cmd:
            idx = indices[step]
            if idx <= cur_idx:
                dist += 6
            dist += idx - cur_idx
            cur_idx = idx
        return dist

    def solve_part_one(self):
        cmd = self.get_input_command()
        return self.get_distance_for_cmd(cmd)

    def solve_part_two(self):
        cmd = self.get_input_command()
        cmd = sorted(cmd, key=lambda x: -float("inf") if x == "r" else -indices[x])
        return self.get_distance_for_cmd(cmd)


solution = SolutionQ2()
print(solution.solve_part_one())
print(solution.solve_part_two())
