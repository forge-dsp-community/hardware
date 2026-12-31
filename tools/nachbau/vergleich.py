#!/usr/bin/env python3
"""Vergleicht das Kupfer eines Nachbaus mit den Originalbildern.   vergleich.py <Projektordner>   (FORGE_PCBS setzen; braucht kicad-cli und pdftoppm)
   grau = beide, rot = nur Original, blau = nur Nachbau. Gedeckt zählt mit einem halben Bildpunkt Toleranz (0,04 mm, Auflösung der Originalbilder)."""
import sys, os, subprocess, tempfile
D = os.path.abspath(sys.argv[1]); sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), D + '/tools']; sys.dont_write_bytecode = True
import numpy as np, cv2, board as B
from PIL import Image, ImageDraw
from rek import Rek, PPM
T = tempfile.mkdtemp(); K = 20 if B.SIZE[0] < 80 else 12; W, H = int(B.SIZE[0] * K), int(B.SIZE[1] * K); ims = []
r = Rek(os.environ['FORGE_PCBS'] + '/' + B.SRC, B.PREFIX, B.LAYERS, B.ORG, **getattr(B, 'REK', {})); M = np.float32([[PPM / K, 0, B.ORG[0]], [0, PPM / K, B.ORG[1]]])
for L in B.LAYERS:
    o = cv2.warpAffine((r.cu[L] * 255).astype(np.uint8), M, (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) > 127
    subprocess.run(['kicad-cli', 'pcb', 'export', 'pdf', '--mode-single', '-l', L, '--black-and-white', '--drill-shape-opt', '0', '-o', T + '/a.pdf', '%s/%s.kicad_pcb' % (D, B.NAME)], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['pdftoppm', '-r', str(25.4 * K), '-x', str(100 * K), '-y', str(100 * K), '-W', str(W), '-H', str(H), '-png', '-singlefile', T + '/a.pdf', T + '/a'], check=True)
    n = np.array(Image.open(T + '/a.png').convert('L')) < 128; im = np.full((H, W, 3), 255, np.uint8); im[n & o] = [160, 160, 160]; im[o & ~n] = [230, 40, 40]; im[n & ~o] = [40, 80, 230]; ims.append((L, Image.fromarray(im)))
    near = cv2.dilate(n.astype(np.uint8), np.ones((3, 3), np.uint8)) > 0; print(L, '%.1f %% des Originalkupfers gedeckt' % (100 * (near & o).sum() / o.sum()))
n = len(ims); c = 2 if W < 1.3 * H or n > 2 else 1; rows = -(-n // c); R = Image.new('RGB', (c * (W + 20), rows * (H + 40)), (255, 255, 255)); d = ImageDraw.Draw(R)
for i, (k, im) in enumerate(ims): x, y = i % c * (W + 20), i // c * (H + 40); d.text((x + 10, y + 8), k, fill=0, font_size=24); R.paste(im, (x, y + 40))
os.makedirs(D + '/images', exist_ok=True); R.quantize(16).save(D + '/images/vergleich-kupfer.png')
