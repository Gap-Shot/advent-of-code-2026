#!/usr/bin/env python3
"""Advent of Code 2026, Day 1: solve both parts of the puzzle."""

import sys
from collections import Counter
from pathlib import Path
from collections import defaultdict
from collections import Counter

INPUT = Path(__file__).parent / "input.txt"


def part1(data: str) -> int:
    counts = defaultdict(lambda: 0)
    for entry in INPUT.read_text().splitlines():
        counts[int(entry)] += 1
    c = Counter(counts)
    top = c.most_common(3)
    ans = top[0][0] * top[1][0] * top[2][0]
    return ans

def part2(data: str) -> int:
    counts = defaultdict(lambda: 0)
    for entry in INPUT.read_text().splitlines():
        counts[int(entry)] += 1
        grid = [
            [0, 0],
            [0, 0],
            [0, 0]
        ]
    val1 = val2 = val3 = 9999
    key1 = key2 = key3 = 0 
    for key, value in counts.items():

        if val3 > val2:
            temp = val3
            val3 = val2
            val2 = temp
            temp = key3
            key3 = key2
            key2 = temp
        
        if val2 > val1:
            temp = val1
            val1 = val2
            val2 = temp

            temp = key1
            key1 = key2
            key2 = temp

        if val3 > val2:
            temp = val3
            val3 = val2
            val2 = temp

            temp = key3
            key3 = key2
            key2 = temp
        
                    
        if value < val1:
            print("changing key to " + str(key))
            key1 = key
            val1 = value
    print(key2)
    ans = key1 * key2 * key3
    return ans

if __name__ == "__main__":
    data = INPUT.read_text()
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))