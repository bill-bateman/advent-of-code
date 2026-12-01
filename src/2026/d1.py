from utils.filestuff import load_file
from collections import Counter
import math

def do_thing(data: str) -> (int, int):
    ids = [int(line.strip()) for line in data.splitlines()]
    c = Counter(ids)
    big = math.prod([num for (num, _count) in c.most_common(3)])
    small = math.prod([num for (num, _count) in c.most_common(len(c))[:-4:-1]])
    return (big, small)

def main():
    print(do_thing(load_file(__file__, "1_test.txt")))
    print(do_thing(load_file(__file__, "1_real.txt")))

if __name__ == "__main__":
    main()
