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
