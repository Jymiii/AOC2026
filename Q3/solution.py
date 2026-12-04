from Solution import Solution


class SolutionQ3(Solution):
    def get_input(self):
        grid = [list(line) for line in self.get_lines()]
        tree_coords = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "#":
                    tree_coords.add((i, j))
        return tree_coords

    def rotated_points_exist(self, point1, point2, tree_coords):
        half_vec = ((point2[0] - point1[0]) / 2, (point2[1] - point1[1]) / 2)
        corner_one = (
            point1[0] + half_vec[0] + -half_vec[1],
            point1[1] + half_vec[1] + half_vec[0],
        )
        corner_two = (
            point1[0] + half_vec[0] + half_vec[1],
            point1[1] + half_vec[1] + -half_vec[0],
        )
        if corner_one in tree_coords and corner_two in tree_coords:
            return True

    def solve_part_one(self):
        tree_coords = self.get_input()
        tree_coords_list = list(tree_coords)
        result = 0
        for i in range(len(tree_coords) - 1):
            for j in range(i + 1, len(tree_coords)):
                tree_i = tree_coords_list[i]
                tree_j = tree_coords_list[j]

                hor_dist = abs(tree_i[0] - tree_j[0])
                ver_dist = abs(tree_i[1] - tree_j[1])

                if hor_dist != ver_dist:
                    continue

                if self.rotated_points_exist(tree_i, tree_j, tree_coords):
                    result += 1

        return result // 2

    def solve_part_two(self):
        tree_coords = self.get_input()
        tree_coords_list = list(tree_coords)
        result = 0
        for i in range(len(tree_coords) - 1):
            for j in range(i + 1, len(tree_coords)):
                tree_i = tree_coords_list[i]
                tree_j = tree_coords_list[j]
                if self.rotated_points_exist(tree_i, tree_j, tree_coords):
                    result += 1

        return result // 2


solution = SolutionQ3()
print(solution.solve_part_one())
print(solution.solve_part_two())
