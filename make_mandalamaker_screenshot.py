#!/usr/bin/env python3
"""make_mandalamaker_screenshot.py - Generate high-aesthetic store screenshot and artwork for Mandala Maker."""
import os
import pathlib
import struct
import zlib

def generate_screenshot(path="mandalamaker_store_screenshot.png", w=1280, h=800):
    bg = (0x12, 0x11, 0x24)  # Deep cosmic purple/indigo
    rows = bytearray()
    for y in range(h):
        rows.append(0)
        for x in range(w):
            # Draw concentric mandala-like radial patterns
            dx = x - w / 2
            dy = y - h / 2
            r = (dx*dx + dy*dy)**0.5
            angle = math_atan2(dy, dx) if 'math_atan2' in globals() else 0
            import math
            angle = math.atan2(dy, dx)
            val = int(abs(math.sin(r * 0.05 + angle * 8))) * 150 + 50
            if r < 300:
                px = (val, (val * 2) % 255, 220)
            else:
                px = bg
            rows += bytes(px)

    def chunk(tag, data):
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)

    data = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(bytes(rows), 9))
            + chunk(b"IEND", b""))
    open(path, "wb").write(data)
    print(f"Generated {path} ({w}x{h})")

if __name__ == "__main__":
    generate_screenshot()
