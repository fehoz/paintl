#!/usr/bin/env python3
"""paintl: litres of paint for the walls of a room."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: wall_area_m2, coats, m2_per_litre."""
    return round(a*b/c,1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: paintl.py wall_area_m2 coats m2_per_litre")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "litres")
