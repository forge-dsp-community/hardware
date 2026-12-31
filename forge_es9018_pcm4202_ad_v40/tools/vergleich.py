#!/usr/bin/env python3
"""Vergleicht das Kupfer der Platine mit den Originalbildern.  vergleich.py <V40-Ordner aus forge-dsp/pcbs> <Platine.kicad_pcb> <Ausgabe.png>
   grau = beide, rot = nur Original, blau = nur Nachbau.  Braucht kicad-cli, pdftoppm, pdfimages, numpy, scipy, opencv, Pillow."""
import sys, subprocess, tempfile, glob
import numpy as np, cv2
from PIL import Image, ImageDraw
from scipy import signal
V, PCB, OUT = sys.argv[1:4]; T = tempfile.mkdtemp(); K = 20; PPM, X0, Y0 = 11.811, 24.5, 681.0
subprocess.run(['pdfimages', '-png', glob.glob(V + '/*.pdf')[0], T + '/ec'], check=True)
W, H = int(53.4 * K), int(56.6 * K); ims = []
for i, (k, e) in enumerate((('F.Cu', 'TOP'), ('In1.Cu', 'ROUTE2'), ('In2.Cu', 'ROUTE3'), ('B.Cu', 'BOTTOM')), 1):
    a = np.array(Image.open(glob.glob(V + '/*-%s.png' % e)[0]).convert('RGB')).astype(int)
    E = ((a != 255).any(-1) & ~(a == 75).all(-1) & ~((a[..., 0] == a[..., 1]) & (a[..., 1] == a[..., 2]))).astype(float)
    t = np.rot90((np.array(Image.open(T + '/ec-%03d.png' % i).convert('RGB')).astype(int).sum(-1) < 200)[80:860, 80:880], 1).astype(float)
    c = signal.fftconvolve(t - t.mean(), (E - E.mean())[::-1, ::-1], mode='valid'); dy, dx = np.unravel_index(c.argmax(), c.shape)
    o = t[dy:dy + E.shape[0], dx:dx + E.shape[1]]
    o = cv2.warpAffine((o * 255).astype(np.uint8), np.float32([[PPM / K, 0, X0], [0, PPM / K, Y0 - 56.39 * PPM]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP) > 127
    subprocess.run(['kicad-cli', 'pcb', 'export', 'pdf', '--mode-single', '-l', k, '--black-and-white', '--drill-shape-opt', '0', '-o', T + '/a.pdf', PCB], check=True, stdout=subprocess.DEVNULL)
    subprocess.run(['pdftoppm', '-r', str(25.4 * K), '-x', str(100 * K), '-y', str(100 * K), '-W', str(W), '-H', str(H), '-png', '-singlefile', T + '/a.pdf', T + '/a'], check=True)
    n = np.array(Image.open(T + '/a.png').convert('L')) < 128; im = np.full((H, W, 3), 255, np.uint8)
    im[n & o] = [160, 160, 160]; im[o & ~n] = [230, 40, 40]; im[n & ~o] = [40, 80, 230]; ims.append((k, Image.fromarray(im)))
    print(k, '%.1f %% des Originalkupfers gedeckt' % (100 * (n & o).sum() / o.sum()))
r = Image.new('RGB', (2 * W + 20, 2 * H + 80), (255, 255, 255)); d = ImageDraw.Draw(r)
for i, (k, im) in enumerate(ims): x, y = i % 2 * (W + 20), i // 2 * (H + 40); d.text((x + 10, y + 8), k, fill=0, font_size=24); r.paste(im, (x, y + 40))
r.quantize(16).save(OUT)
