"""Punkt im Umriss, ohne numpy (für das KiCad-Python)"""
import math
def _flat(ring):
    out = []
    for q in ring:
        if q[0] == 'arc': out += [q[1], q[2]]
        else: out.append(q)
    return out
def inside(outline, x, y):
    r = False
    for ring in outline:
        p = _flat(ring)
        for (ax, ay), (bx, by) in zip(p, p[1:] + p[:1]):
            if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax: r = not r
    return r
