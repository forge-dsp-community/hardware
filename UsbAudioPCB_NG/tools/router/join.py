# Puts the results of the two sides together:  python3 tools/router/join.py mainboard.txt usb.txt result.txt
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/..')
from placement import side
a, b, out = sys.argv[1:]
lines = [l for l in open(a) if side(l.split()[1]) == 'MB'] + [l for l in open(b) if side(l.split()[1]) == 'USB']
open(out, 'w').writelines(lines)
