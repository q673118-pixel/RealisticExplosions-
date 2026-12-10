#!/usr/bin/env python3
"""Generate deterministic RGBA particle sprites for the Sunrise content package."""
from __future__ import annotations
import math
import random
import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "realistic_explosions" / "textures" / "particle"
SIZE = 64

def smooth_noise(x: float, y: float, rng: random.Random, scale: float) -> float:
    gx, gy = math.floor(x / scale), math.floor(y / scale)
    fx, fy = x / scale - gx, y / scale - gy
    def value(ix: int, iy: int) -> float:
        seed = (ix * 374761393 + iy * 668265263) & 0xffffffff
        local = random.Random(seed ^ rng.seed_value).random()
        return local
    sx, sy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = value(gx, gy), value(gx + 1, gy)
    c, d = value(gx, gy + 1), value(gx + 1, gy + 1)
    return (a + (b - a) * sx) * (1 - sy) + (c + (d - c) * sx) * sy

def png_chunk(kind: bytes, data: bytes) -> bytes:
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)

def save_png(path: Path, pixels: bytearray) -> None:
    rows = b"".join(b"\x00" + bytes(pixels[y * SIZE * 4:(y + 1) * SIZE * 4]) for y in range(SIZE))
    header = struct.pack(">IIBBBBB", SIZE, SIZE, 8, 6, 0, 0, 0)
    image = b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", header) + png_chunk(b"IDAT", zlib.compress(rows, 9)) + png_chunk(b"IEND", b"")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(image)

def explosion_frame(frame: int) -> bytearray:
    pixels = bytearray(SIZE * SIZE * 4)
    t = frame / 11
    rng = random.Random(9100 + frame)
    rng.seed_value = 9100 + frame
    for y in range(SIZE):
        for x in range(SIZE):
            dx, dy = (x - 31.5) / 31, (y - 31.5) / 31
            radius = math.hypot(dx, dy)
            angle = math.atan2(dy, dx)
            n = smooth_noise(x + frame * 2, y - frame, rng, 7) * .55 + smooth_noise(x, y, rng, 3) * .30 + rng.random() * .15
            edge = .80 + .20 * math.sin(angle * 7 + frame * .38) + .13 * math.sin(angle * 13 - frame * .23) + (n - .5) * .32
            plume_radius = .19 + .34 * math.sin(t * .88 * math.pi / 2)
            body = max(0.0, min(1.0, (plume_radius * edge - radius) * 18 + .5))
            core = max(0.0, 1 - radius / (.10 + .08 * (1 - t)))
            alpha = max(0.0, min(1.0, body * (1 - .22 * t) + core * .45)) * (1 - max(0.0, t - .65) * 1.9)
            heat = max(0.0, min(1.0, (plume_radius * .78 - radius) * 8))
            flicker = n * .18
            if radius < plume_radius * .30:
                red, green, blue = 255, 245 - 45 * t, 205 - 130 * t
            elif radius < plume_radius * .56:
                red, green, blue = 255, 190 - 95 * t, 45 - 35 * t
            else:
                red, green, blue = 245 - 55 * t, 90 - 50 * t, 18
            i = (y * SIZE + x) * 4
            pixels[i:i + 4] = bytes((max(0, min(255, int(red * (.86 + flicker)))), max(0, min(255, int(green * (.86 + flicker)))), max(0, min(255, int(blue * (.86 + flicker)))), int(255 * max(0, min(1, alpha + heat * .15)))))
    return pixels

def smoke_frame(frame: int) -> bytearray:
    pixels = bytearray(SIZE * SIZE * 4)
    t = frame / 7
    rng = random.Random(7300 + frame)
    rng.seed_value = 7300 + frame
    for y in range(SIZE):
        for x in range(SIZE):
            dx, dy = (x - 31.5) / 30, (y - 31.5) / 30
            radius = math.hypot(dx, dy)
            n = smooth_noise(x + frame * 3, y - frame * 2, rng, 9) * .65 + smooth_noise(x, y, rng, 4) * .35
            edge = .82 + .17 * math.sin(math.atan2(dy, dx) * 5 + frame * .4) + (n - .5) * .42
            plume_radius = .22 + .22 * t
            alpha = max(0.0, min(1.0, (plume_radius * edge - radius) * 9 + .15)) * ((1 - t) * .82 + .18)
            shade = int(48 + n * 48)
            i = (y * SIZE + x) * 4
            pixels[i:i + 4] = bytes((shade, min(255, shade + 2), min(255, shade + 5), int(220 * alpha)))
    return pixels

def main() -> None:
    for frame in range(12):
        save_png(OUT / f"explosion_{frame:02d}.png", explosion_frame(frame))
    for frame in range(8):
        save_png(OUT / f"smoke_{frame:02d}.png", smoke_frame(frame))
    print("Generated 12 explosion frames and 8 smoke frames (64x64 RGBA).")

if __name__ == "__main__":
    main()
