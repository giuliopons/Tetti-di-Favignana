#!/usr/bin/env python3
"""Ricava tetti.js dalle immagini della cartografia catastale (Agenzia delle Entrate, WMS, livello fabbricati).

Uso:
  1. Aprire gli indirizzi elencati in riquadri.csv e salvare ogni immagine in una cartella,
     con il nome della colonna "file" (l'estensione può essere .png o .jpg).
  2. pip install opencv-python-headless numpy
  3. python3 estrai_tetti.py CARTELLA tetti.js

I riquadri 00-03 coprono il paese a scala doppia e sostituiscono quelli generali.
Un riquadro mancante viene segnalato e saltato.
"""
import csv, glob, json, os, sys
import cv2
import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
CARTELLA, USCITA = sys.argv[1], sys.argv[2]
LON0, LAT0, LON1, LAT1 = 12.268, 37.9035, 12.3875, 37.9635   # area del mosaico
PASSO = 6.25e-6                                              # gradi per pixel del mosaico
MX = 111320 * np.cos(np.radians(37.93))                      # metri per grado di longitudine
MY = 110990                                                  # metri per grado di latitudine
AREA_MIN, AREA_MAX = 20, 600                                 # m²: fuori da qui il tetto è escluso

# 1. Mosaico: quanto ogni pixel è arancione (il colore dei fabbricati nel servizio)
righe = list(csv.DictReader(open(os.path.join(QUI, 'riquadri.csv'))))
mos = np.zeros((int((LAT1 - LAT0) / PASSO), int((LON1 - LON0) / PASSO)), np.uint8)
for k in list(range(4, len(righe))) + [0, 1, 2, 3]:
    r = righe[k]
    trovati = glob.glob(os.path.join(CARTELLA, r['file'][:-4] + '.*'))
    if not trovati:
        print('manca', r['file'])
        continue
    im = cv2.imread(trovati[0])
    x, y, w, h = (float(r[c]) for c in ('lon', 'lat', 'larghezza', 'altezza'))
    b, g, rr = (im[..., i].astype(np.float32) for i in (0, 1, 2))
    o = np.clip((rr - b) / 220, 0, 1)
    o[(rr - g) < 40] = 0
    o[((g - b) < 35) & (rr > 150) & (g < 120) & (b > 25)] = 0      # scritta rossa di attribuzione
    o = o[:int(990 * im.shape[1] / 1920)]
    gw, gh = round(w / PASSO), round(h / PASSO)
    o = cv2.resize(o, (gw, gh), interpolation=cv2.INTER_CUBIC if k > 3 else cv2.INTER_LINEAR)
    a = np.clip(o * 255, 0, 255).astype(np.uint8)
    cx, cy = round((x - LON0) / PASSO), round((LAT1 - (y + h)) / PASSO)
    t = mos[max(cy, 0):cy + gh, cx:cx + gw]
    mos[max(cy, 0):cy + gh, cx:cx + gw] = a[max(-cy, 0):][:t.shape[0], :t.shape[1]]

# 2. Sagome: ogni macchia separata dai contorni neri è un edificio
costa = json.load(open(os.path.join(QUI, 'costa.json')))[0]
cp = np.array([[(a - LON0) / PASSO, (LAT1 - b) / PASSO] for a, b in costa], np.float32).reshape(-1, 1, 2)
px, py = PASSO * MX, PASSO * MY
n, lab, st, cen = cv2.connectedComponentsWithStats((mos > 128).astype(np.uint8), connectivity=4)
case, altri = [], []
for i in range(1, n):
    x, y, w, h, a = st[i]
    if a < 8:
        continue
    lon, lat = LON0 + cen[i][0] * PASSO, LAT1 - cen[i][1] * PASSO
    paese = 12.3225 < lon < 12.3417 and 37.9247 < lat < 37.9346
    m = cv2.copyMakeBorder((lab[y:y+h, x:x+w] == i).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT)
    cs, _ = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    per = sum(cv2.arcLength((c * [px, py]).astype(np.float32), True) for c in cs) * .92
    area = a * px * py + per * (.25 if paese else .5)             # recupera metà del contorno nero
    riva = cv2.pointPolygonTest(cp, (float(cen[i][0]), float(cen[i][1])), True) * .6   # m, negativo = in mare
    if riva < -60:
        continue
    fuori = max(cs, key=cv2.contourArea)
    p = cv2.approxPolyDP(fuori, 1.1 if paese else 1.3, True)[:, 0, :]
    if len(p) < 3:
        p = cv2.boxPoints(cv2.minAreaRect(fuori))
    p = p + [x - .5, y - .5]
    # 3. Esclusioni per posizione
    escluso = (12.3203 < lon < 12.3239 and 37.9288 < lat < 37.9318       # ex stabilimento Florio
               or 12.3265 < lon < 12.3276 and 37.9272 < lat < 37.9283    # carcere
               or abs(lon - 12.34207) < .0009 and abs(lat - 37.9343) < .0007   # centrale
               or riva < -4 and 12.3235 < lon < 12.3275)                 # moli del porto
    (case if AREA_MIN <= area <= AREA_MAX and not escluso else altri).append((float(area), p.tolist()))

# 4. Scrittura: mezzi metri, primo punto assoluto e poi differenze
def codifica(p):
    q = np.round(np.array(p) * [px * 2, py * 2]).astype(int)
    d, ox, oy = [], 0, 0
    for x, y in q:
        if d and (x, y) == (ox, oy):
            continue
        d += [int(x - ox), int(y - oy)]
        ox, oy = int(x), int(y)
    return ','.join(map(str, d))

np.random.default_rng(7).shuffle(case)          # ordine di accensione: casuale ma sempre uguale
c = [[round((a - LON0) * MX), round((LAT1 - b) * MY)] for a, b in costa]
linea = [c[0]]
for q in c[1:]:
    if abs(q[0] - linea[-1][0]) + abs(q[1] - linea[-1][1]) > 8:
        linea.append(q)
with open(USCITA, 'w') as f:
    f.write('// Tetti di Favignana ricavati dalla cartografia catastale (Agenzia delle Entrate, WMS fabbricati).\n'
            '// CASE: "area in m²,dx,dy,..." per ogni tetto, separati da |. Coordinate in mezzi metri, primo punto assoluto, poi differenze. ALTRI: edifici esclusi, senza area.\n'
            '// COSTA: metri. Origine: 12.268 E, 37.9635 N.\n')
    f.write('const COSTA=[' + ','.join(f'{x},{y}' for x, y in linea) + '];\n')
    f.write('const CASE="' + '|'.join(f'{round(a)},{codifica(p)}' for a, p in case) + '";\n')
    f.write('const ALTRI="' + '|'.join(codifica(p) for a, p in altri if a > 12) + '";\n')
tot = sum(a for a, _ in case)
print(f'tetti nel conto: {len(case)}, {tot:.0f} m²; esclusi: {len(altri)}, {sum(a for a, _ in altri):.0f} m²')
