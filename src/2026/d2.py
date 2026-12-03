from utils.filestuff import load_file
from collections import Counter

WAYPOINTS = 'roygbv'
WAYPOINT_MAP = {c:i for (i, c) in enumerate(WAYPOINTS)}

def dist(c1, c2) -> int:
    i = WAYPOINT_MAP[c1]
    i2 = WAYPOINT_MAP[c2]

    d = i2 - i
    if d <= 0:
        d += 6
    return d

def part1(input: str) -> int:
    pos = 'r'
    total = 0

    for c in input:
        total += dist(pos, c)
        pos = c

    return total

def part2(input: str) -> int:
    counter = Counter(input)

    pos = 'r'
    total = 0
    total += 6 * counter['r']

    for c in WAYPOINTS[1:][::-1]:
        if c in counter and counter[c] > 0:
            total += dist(pos, c)
            pos = c
            total += 6 * (counter[c]-1)

    return total

def main():
    if (x:=part1("obbvb"))!=16:
        print(x)
    if (x:=part1("roygbv"))!=11:
        print(x)
    if (x:=part1("vbgyor"))!=30:
        print(x)
    if (x:=part1("vvvvvv"))!=35:
        print(x)
    print(part1(load_file(__file__, "2_real.txt").strip()))

    if (x:=part2("rybryb"))!=32:
        print(x)
    print(part2(load_file(__file__, "2_real.txt").strip()))

if __name__=="__main__":
    main()

