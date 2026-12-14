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

    return (x_min <= x <= x_max) and (y_min <= y <= y_max)


def point_in_hexagon(x,y,cx, cy,a):
    dx = abs(x - cx)
    dy = abs(y - cy)

    b = a * (math.sqrt(3) / 2.0)

    if dx > a or dy > b:
        return False
    return (b * dx + 0.5 * a * dy) <= (a * b)

def hex_in_care_area(xy,corners,visited,a):

    cx,cy = xy
    for x,y in corners:
        if point_in_hexagon(x,y,cx,cy,a):
            visited[corners.index((x,y))] = True
            return True

    hex_corners = [(cx + a*math.cos(angle*math.pi/180), cy + a*math.sin(angle*math.pi/180)) for angle in (0,60,120,180,240,300)]

    for x,y in hex_corners:
        if point_in_care_area(x,y,corners):
            return True    
    
    return False

def process(die):
    a = die['side']
    for x,y,w,h in die['care_areas']:
        result = []
        corners = [(x,y),(x+w,y),(x,y+h),(x+w,y+h)]
        visited = [False]*4
        hex_cen = deque()
        hex_cen.append((x+a/2,y+((3**0.5)*a/2)))
        visited[0] = True
        while not all(visited):
    
            cen = hex_cen.popleft()
            result.append(cen)
            possible_hex = [(round(x+a*math.cos(angle*math.pi/180),4),round(y+a*math.sin(angle*math.pi/180),4)) for angle in [90,30,330]]                

            for xy in possible_hex:
                if xy not in hex_cen and hex_in_care_area(xy,corners,visited,a):
                    print(hex_cen)
                    hex_cen.append(xy)

        while hex_cen:
            result.append(hex_cen.popleft())                
    return result

x = process(dies[0])
print(x)
'''
for i in dies:
    process(i)
'''
