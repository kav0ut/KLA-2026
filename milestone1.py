import json
from collections import deque
import math

with open("Milestone1_input.json") as f:
    dies = json.loads(f.read())


def point_in_care_area(x, y, corners):
    xs = [c[0] for c in corners]
    ys = [c[1] for c in corners]
    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)
    return (round(x_min,6) < round(x,6) < round(x_max,6)) and (round(y_min,6) < round(y,6) < round(y_max,6))

def point_in_hexagon(x, y, cx, cy, side):
    dx = abs(x - cx)
    dy = abs(y - cy)
    b = side * (math.sqrt(3) / 2.0)
    if dx >= round(side,6) or dy >= round(b,6):
        return False
    return round((b * dx + 0.5 * side * dy),6) < round((side * b),6)

def hex_in_care_area(xy, corners, side):
    a = False
    cx, cy = xy
    for (x, y) in corners:
        if point_in_hexagon(x, y, cx, cy, side):
            a = True
    hex_corners = [
        (cx + side * math.cos(angle * math.pi / 180), cy + side * math.sin(angle * math.pi / 180))
        for angle in (0, 60, 120, 180, 240, 300)
    ]
    if any(point_in_care_area(x, y, corners) for x, y in hex_corners):
        return True
    if point_in_care_area(cx, cy, corners):
        return True
    return a

def process(die):
    a = die['side']
    b = math.sqrt(3) * a
    result = []
    seen = set()

    for x, y, w, h in die['care_areas']:
        corners = [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]


        cx, cy = (x + a / 2, y + ((3 ** 0.5) * a / 2))
        hex_cen = deque()
        start_key = (round(cx, 6), round(cy, 6))
        if start_key not in seen:
            seen.add(start_key)
            hex_cen.append((cx, cy))
        
        while hex_cen:
            cen = hex_cen.popleft()
            result.append(cen)
            cx, cy = cen
            possible_hex = [
                (cx + 1.5 * a, cy + b / 2),
                (cx, cy + b),
                (cx + 1.5 * a, cy - b / 2)
            ]
            for xy in possible_hex:
                key = (round(xy[0], 6), round(xy[1], 6))
                if key not in seen:
                    seen.add(key)
                    if hex_in_care_area(xy, corners, a):
                        hex_cen.append(xy)
    return result

results = []
for i in dies:
    x = process(i)
    results.append(x)

print(len(results[0]))
with open("output.json", 'w') as f:
    p = json.dumps(results)
    f.write(p)

