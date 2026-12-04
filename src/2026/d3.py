from utils.filestuff import load_file


def parse_data(data: str) -> list[list[bool]]:
	return [
		[c=='#' for c in line.strip()]
		for line in data.strip().splitlines()
	]

def check(grid: list[list[bool]], i: int, j: int) -> bool:
	return i>=0 and i<len(grid) and j>=0 and j<len(grid[i]) and grid[i][j]

def solve(data: str, part1: bool = True) -> int:
	"""
	>>> solve("#.#.#\\n"
	... 	 ".....\\n"
	... 	 "#.#.#\\n"
	... 	 ".....\\n"
	... 	 "#.#.#")
	5

	>>> solve("#####\\n"
	... 	 "#####\\n"
	... 	 "#####\\n"
	... 	 "#####\\n"
	... 	 "#####")
	30

	>>> solve(".#...\\n"
	... 	  "....#\\n"
	... 	  ".....\\n"
	... 	  "#....\\n"
	... 	  "...#.\\n", part1=False)
	1


	>>> solve("#.###\\n"
	... 	  ".##.#\\n"
	... 	  "##.##\\n"
	... 	  ".#.#.\\n"
	... 	  ".##.#", part1=False)
	5

	>>> solve("#######\\n"
	... "#######\\n"
	... "#######\\n"
	... "#######\\n"
	... "#######\\n"
	... "#######\\n"
	... "#######", part1=False)
	196

	"""

	squares = 0
	grid = parse_data(data)

	for i, line in enumerate(grid):
		for j, c in enumerate(line):
			if not c:
				continue

			for d1 in range(1, len(line[j:])):
				for d2 in range(len(grid[i+1:])):

					if d2 > 0 and part1:
						# only the "normal" square
						break

					if (
						check(grid, i+d2, j+d1)
						and check(grid, i+d1, j-d2)
						and check(grid, i+d1+d2, j+d1-d2)
					):
						squares += 1

	return squares

def main():
	print(solve(load_file(__file__, "3_real.txt"), part1=True))
	print(solve(load_file(__file__, "3_real.txt"), part1=False))

if __name__=="__main__":
	main()