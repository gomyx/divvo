# divvo

Clock page CLK2612261530A, published 2026-12-26 15:30 UTC.

Two cheap parts can let a fussy input read a battery it could never touch directly.

This folder holds `divvo`, a short script for the output voltage of a two resistor divider, with no packages to install.

## Running

Try `divvo` with a typical set of inputs:

```sh
python3 divvo.py 9 4700 10000
```

What `divvo` writes back:

```
6.122 volts out
```

Inputs for `divvo` are positional: vin, r_top, r_bottom.

## Behaviour

Expect a single line of output from `divvo`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.

## Worked values

A grid of answers produced by running `divvo`, holding r_bottom at 10000.

| vin | r_top | divvo says |
|---|---|---|
| 3.3 | 1000 | 3.0 volts out |
| 3.3 | 2200 | 2.705 volts out |
| 3.3 | 4700 | 2.245 volts out |
| 3.3 | 10000 | 1.65 volts out |
| 3.3 | 47000 | 0.579 volts out |
| 5 | 1000 | 4.545 volts out |
| 5 | 2200 | 4.098 volts out |
| 5 | 4700 | 3.401 volts out |
| 5 | 10000 | 2.5 volts out |
| 5 | 47000 | 0.877 volts out |
| 9 | 1000 | 8.182 volts out |
| 9 | 2200 | 7.377 volts out |
| 9 | 4700 | 6.122 volts out |
| 9 | 10000 | 4.5 volts out |
| 9 | 47000 | 1.579 volts out |
| 12 | 1000 | 10.909 volts out |
| 12 | 2200 | 9.836 volts out |
| 12 | 4700 | 8.163 volts out |
| 12 | 10000 | 6.0 volts out |
| 12 | 47000 | 2.105 volts out |
| 24 | 1000 | 21.818 volts out |
| 24 | 2200 | 19.672 volts out |
| 24 | 4700 | 16.327 volts out |
| 24 | 10000 | 12.0 volts out |
| 24 | 47000 | 4.211 volts out |

## Assumptions

The load on the output is taken to be negligible. Anything drawing real current will pull the voltage below this.

## Source

`divvo.py` is short enough to show here:

```python
#!/usr/bin/env python3
"""divvo: output voltage of a two resistor divider."""
import sys


def calc(vin, r_top, r_bottom):
    """divvo takes vin, r_top, r_bottom."""
    return round(vin*r_bottom/(r_top+r_bottom), 3)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: divvo.py vin r_top r_bottom")
    divvo_in = [float(x) for x in sys.argv[1:]]
    print(calc(*divvo_in), "volts out")
```
## Sample calls

The `divvo` grid again, as commands you can paste.

```console
$ python3 divvo.py 3.3 1000 10000
3.0 volts out
$ python3 divvo.py 3.3 2200 10000
2.705 volts out
$ python3 divvo.py 3.3 4700 10000
2.245 volts out
$ python3 divvo.py 3.3 10000 10000
1.65 volts out
$ python3 divvo.py 3.3 47000 10000
0.579 volts out
$ python3 divvo.py 5 1000 10000
4.545 volts out
$ python3 divvo.py 5 2200 10000
4.098 volts out
$ python3 divvo.py 5 4700 10000
3.401 volts out
$ python3 divvo.py 5 10000 10000
2.5 volts out
$ python3 divvo.py 5 47000 10000
0.877 volts out
$ python3 divvo.py 9 1000 10000
8.182 volts out
$ python3 divvo.py 9 2200 10000
7.377 volts out
$ python3 divvo.py 9 4700 10000
6.122 volts out
$ python3 divvo.py 9 10000 10000
4.5 volts out
$ python3 divvo.py 9 47000 10000
1.579 volts out
$ python3 divvo.py 12 1000 10000
10.909 volts out
$ python3 divvo.py 12 2200 10000
9.836 volts out
$ python3 divvo.py 12 4700 10000
8.163 volts out
$ python3 divvo.py 12 10000 10000
6.0 volts out
$ python3 divvo.py 12 47000 10000
2.105 volts out
$ python3 divvo.py 24 1000 10000
21.818 volts out
$ python3 divvo.py 24 2200 10000
19.672 volts out
$ python3 divvo.py 24 4700 10000
16.327 volts out
$ python3 divvo.py 24 10000 10000
12.0 volts out
$ python3 divvo.py 24 47000 10000
4.211 volts out
```

## From Python

The function behind `divvo` can be called directly:

```python
>>> from divvo import calc
>>> calc(9.0, 4700.0, 10000.0)
6.122
```

