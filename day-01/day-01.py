from pathlib import Path
from collections import Counter

## given a list of ints, find the three most common and return their product

def most_common(inp: list[int], n: int) -> list[int]:
   counter = Counter(inp)
   return [el for (el,_) in counter.most_common(n)]

def least_common(inp: list[int], n: int) -> list[int]:
    counter = Counter(inp)
    counted_items = list(counter.items())
    print(f"cis: {counted_items[0]}")
    sorted_reverse = sorted(counted_items, key=lambda el: el[1])
    print(f"cis: {sorted_reverse[0]}")

    least_common = [k for k,_ in sorted_reverse[:n]]
    return least_common

def product(a: int,b: int,c:int) -> int:
    return a * b * c


if __name__=="__main__":
    inp = []
    with open(Path(__file__).with_name("input.txt")) as file:
        for line in file:
            inp.append(int(line))

    print(product(*least_common(inp, 3)))
