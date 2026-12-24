# paintl

Clock page CLK2612241800A, published 2026-12-24 18:00 UTC.

paintl is one small Python file that works out the litres of paint for the walls of a room. It needs Python 3 and nothing else.

## Table

Every row below was printed by the script itself, with m2_per_litre fixed at 12.

| wall_area_m2 | coats | result |
|---|---|---|
| 12 | 1 | 1.0 litres |
| 12 | 2 | 2.0 litres |
| 12 | 3 | 3.0 litres |
| 12 | 4 | 4.0 litres |
| 12 | 5 | 5.0 litres |
| 20 | 1 | 1.7 litres |
| 20 | 2 | 3.3 litres |
| 20 | 3 | 5.0 litres |
| 20 | 4 | 6.7 litres |
| 20 | 5 | 8.3 litres |
| 28 | 1 | 2.3 litres |
| 28 | 2 | 4.7 litres |
| 28 | 3 | 7.0 litres |
| 28 | 4 | 9.3 litres |
| 28 | 5 | 11.7 litres |
| 36 | 1 | 3.0 litres |
| 36 | 2 | 6.0 litres |
| 36 | 3 | 9.0 litres |
| 36 | 4 | 12.0 litres |
| 36 | 5 | 15.0 litres |
| 45 | 1 | 3.8 litres |
| 45 | 2 | 7.5 litres |
| 45 | 3 | 11.2 litres |
| 45 | 4 | 15.0 litres |
| 45 | 5 | 18.8 litres |
| 60 | 1 | 5.0 litres |
| 60 | 2 | 10.0 litres |
| 60 | 3 | 15.0 litres |
| 60 | 4 | 20.0 litres |
| 60 | 5 | 25.0 litres |

## From Python

```python
>>> from paintl import calc
>>> calc(28, 3, 12)
'7.0'
```

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 paintl.py 12 1 12
1.0 litres
$ python3 paintl.py 12 2 12
2.0 litres
$ python3 paintl.py 12 3 12
3.0 litres
$ python3 paintl.py 12 4 12
4.0 litres
$ python3 paintl.py 12 5 12
5.0 litres
$ python3 paintl.py 20 1 12
1.7 litres
$ python3 paintl.py 20 2 12
3.3 litres
$ python3 paintl.py 20 3 12
5.0 litres
$ python3 paintl.py 20 4 12
6.7 litres
$ python3 paintl.py 20 5 12
8.3 litres
$ python3 paintl.py 28 1 12
2.3 litres
$ python3 paintl.py 28 2 12
4.7 litres
$ python3 paintl.py 28 3 12
7.0 litres
$ python3 paintl.py 28 4 12
9.3 litres
$ python3 paintl.py 28 5 12
11.7 litres
$ python3 paintl.py 36 1 12
3.0 litres
$ python3 paintl.py 36 2 12
6.0 litres
$ python3 paintl.py 36 3 12
9.0 litres
$ python3 paintl.py 36 4 12
12.0 litres
$ python3 paintl.py 36 5 12
15.0 litres
$ python3 paintl.py 45 1 12
3.8 litres
$ python3 paintl.py 45 2 12
7.5 litres
$ python3 paintl.py 45 3 12
11.2 litres
$ python3 paintl.py 45 4 12
15.0 litres
$ python3 paintl.py 45 5 12
18.8 litres
$ python3 paintl.py 60 1 12
5.0 litres
$ python3 paintl.py 60 2 12
10.0 litres
$ python3 paintl.py 60 3 12
15.0 litres
$ python3 paintl.py 60 4 12
20.0 litres
$ python3 paintl.py 60 5 12
25.0 litres
```

## Source

```python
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
```
## Run it

```sh
python3 paintl.py 28 3 12
```

Output:

```
7.0 litres
```

The arguments, in order, are wall_area_m2, coats, m2_per_litre. All of them are plain numbers.

## About the numbers

Subtract doors and windows before you enter the area. Fresh plaster drinks a mist coat that this figure does not include.

## Behaviour

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

