#!/usr/bin/env python3
"""
Generate the start-point map thumbnails under design/maps/.

Fetches real OpenStreetMap tiles, composites a small area around each
route's start point, and drops a pin — no drawn path, since we don't have
verified GPS polylines for these routes (see README: "distance comes
first," not a claim of survey-grade route accuracy).

Requires: curl (for tile fetches — sidesteps Python's occasionally
missing CA bundle) and Pillow (`pip install pillow`).

Usage: python3 scripts/make-maps.py
Map data (c) OpenStreetMap contributors — https://www.openstreetmap.org/copyright
Fetches tiles from tile.openstreetmap.org; keep volume low and the
User-Agent below identifying, per OSM's tile usage policy.
"""

import math
import io
import os
import subprocess
import time

USER_AGENT = "RobinsonsRuns-ConceptSketch/1.0 (personal project, low volume, contact via github.com/jreGH)"
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(SCRIPT_DIR, "..", "design", "maps")
ZOOM = 15
GRID = 3
TILE_PX = 256
OUT_SIZE = (400, 300)
DAWN = (217, 113, 74, 255)
DAWN_SOFT = (217, 113, 74, 70)

# name -> (lat, lng) for each route family's start point. Keep in sync with
# the "start" field in routes/*.json.
ROUTES = [
    ("nyc-prospect-outer-loop", 40.6728, -73.9702),
    ("nyc-first-light-on-the-bridge", 40.7028, -73.9903),
    ("nyc-under-the-bridges", 40.7796, -73.9219),
    ("nyc-the-pier-road", 40.6746, -74.0113),
    ("nyc-riverside-north", 40.7930, -73.9788),
    ("nyc-brownstone-miles", 40.6896, -73.9743),
    ("london-victoria-park-and-the-cut", 51.5362, -0.0392),
    ("london-round-the-serpentine", 51.5109, -0.1755),
    ("london-up-hampstead-heath", 51.5548, -0.1632),
    ("london-dawn-on-tower-bridge", 51.5035, -0.0765),
]


def deg2num(lat_deg, lon_deg, zoom):
    lat_rad = math.radians(lat_deg)
    n = 2.0 ** zoom
    xtile = (lon_deg + 180.0) / 360.0 * n
    ytile = (1.0 - math.log(math.tan(lat_rad) + 1 / math.cos(lat_rad)) / math.pi) / 2.0 * n
    return xtile, ytile


def fetch_tile(x, y, z):
    from PIL import Image
    url = f"https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    result = subprocess.run(
        ["curl", "-s", "-A", USER_AGENT, "--max-time", "15", url],
        capture_output=True, check=True,
    )
    return Image.open(io.BytesIO(result.stdout)).convert("RGB")


def make_map(lat, lon, out_path):
    from PIL import Image, ImageDraw

    xtile_f, ytile_f = deg2num(lat, lon, ZOOM)
    cx, cy = int(xtile_f), int(ytile_f)
    half = GRID // 2
    canvas = Image.new("RGB", (GRID * TILE_PX, GRID * TILE_PX))
    for dx in range(-half, half + 1):
        for dy in range(-half, half + 1):
            tile = fetch_tile(cx + dx, cy + dy, ZOOM)
            canvas.paste(tile, ((dx + half) * TILE_PX, (dy + half) * TILE_PX))
            time.sleep(0.25)  # be polite to tile.openstreetmap.org

    px = (xtile_f - (cx - half)) * TILE_PX
    py = (ytile_f - (cy - half)) * TILE_PX
    left, top = int(px - OUT_SIZE[0] / 2), int(py - OUT_SIZE[1] / 2)
    cropped = canvas.crop((left, top, left + OUT_SIZE[0], top + OUT_SIZE[1])).convert("RGBA")

    draw = ImageDraw.Draw(cropped, "RGBA")
    ccx, ccy = OUT_SIZE[0] / 2, OUT_SIZE[1] / 2

    halo_r = 22
    draw.ellipse([ccx - halo_r, ccy - halo_r, ccx + halo_r, ccy + halo_r], fill=DAWN_SOFT, outline=DAWN, width=1)
    r = 7
    draw.ellipse([ccx - r, ccy - r, ccx + r, ccy + r], fill=DAWN, outline=(255, 255, 255, 255), width=2)

    cropped.convert("RGB").save(out_path, "PNG", optimize=True)
    print(f"saved {out_path} ({os.path.getsize(out_path)} bytes)")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, lat, lon in ROUTES:
        make_map(lat, lon, os.path.join(OUT_DIR, f"{name}.png"))
