"""Points on land for the Earth in the satellite shot, from Natural Earth (public domain) by way of the npm
package world-atlas: python land_points.py land-110m.json land.npy   (needs shapely, topojson)"""

import json
import sys

import numpy as np
import shapely
from shapely.geometry import MultiPolygon, Polygon

topo = json.load(open(sys.argv[1]))
sc, tr = topo["transform"]["scale"], topo["transform"]["translate"]
arcs = [np.cumsum(np.array(a), axis=0) * sc + tr for a in topo["arcs"]]


def ring(ids):
    return np.vstack([arcs[i] if i >= 0 else arcs[~i][::-1] for i in ids])


polys = []
for g in topo["objects"]["land"]["geometries"]:
    for p in g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]:
        polys.append(Polygon(ring(p[0]), [ring(h) for h in p[1:]]).buffer(0))
land = shapely.union_all(polys)
n = 42000  # even spread over the sphere (Fibonacci lattice)
i = np.arange(n) + 0.5
lat, lon = np.degrees(np.arcsin(1 - 2 * i / n)), (i * 137.50776405) % 360 - 180
keep = shapely.contains_xy(land, lon, lat)
np.save(sys.argv[2], np.stack([lat[keep], lon[keep]], 1).astype(np.float16))
print(keep.sum(), "points")
