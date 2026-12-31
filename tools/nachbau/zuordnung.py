"""Nur die Zuordnung prüfen (schnell): passt jedes Pad aus board.py zum Originalkupfer?   zuordnung.py <Projektordner>   (FORGE_PCBS setzen)"""
import sys, os, importlib
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), sys.argv[1] + '/tools']
import board as B; from rek import Rek; import match
r = Rek(os.environ['FORGE_PCBS'] + '/' + B.SRC, B.PREFIX, B.LAYERS, B.ORG, **getattr(B, 'REK', {})); Q = match.original(B.PARTS); print(match.solve(r, Q, **getattr(B, 'SOLVE', {}))[0]); print([(p['ref'], p['at']) for p in Q])
