from Solution import Solution


class SolutionQ4(Solution):
    def prefix_size_n_fits(self, barcode, length):
        cur = list("*" * length)

        for idx in range(0, len(barcode), length):
            for offset in range(length):
                if idx + offset >= len(barcode):
                    return True
                if barcode[idx + offset] == "?":
                    continue
                elif barcode[idx + offset] != cur[offset]:
                    if cur[offset] == "*":
                        cur[offset] = barcode[idx + offset]
                    else:
                        return False
        return True

    def solve_part_one(self):
        barcodes = self.get_lines()
        result = 0
        for barcode in barcodes:
            for length in range(1, len(barcode) + 1):
                if self.prefix_size_n_fits(barcode, length):
                    result += length
                    break

        return result

    def solve_part_two(self):
        barcodes = self.get_lines()
        barcode = "".join(barcodes)
        result = 0
        for length in range(1, len(barcode) + 1):
            if self.prefix_size_n_fits(barcode, length):
                result += length
                break

        return result


solution = SolutionQ4()
print(solution.solve_part_one())
print(solution.solve_part_two())
