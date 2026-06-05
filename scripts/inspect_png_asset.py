#!/usr/bin/env python3
"""Inspect mechanical properties of PNG game assets.

Checks dimensions, alpha-channel presence, transparent borders, and spritesheet
grid divisibility without external dependencies.
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
import zlib
from pathlib import Path


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


class PngError(Exception):
    pass


def parse_grid(value: str) -> tuple[int, int]:
    normalized = value.lower().replace(" ", "")
    if "x" not in normalized:
        raise argparse.ArgumentTypeError("grid must be formatted as COLUMNSxROWS, e.g. 4x2")
    left, right = normalized.split("x", 1)
    try:
        columns = int(left)
        rows = int(right)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("grid values must be integers") from exc
    if columns <= 0 or rows <= 0:
        raise argparse.ArgumentTypeError("grid values must be positive")
    return columns, rows


def read_chunks(path: Path) -> tuple[dict[str, int], dict[bytes, list[bytes]]]:
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise PngError("not a PNG file")

    offset = len(PNG_SIGNATURE)
    chunks: dict[bytes, list[bytes]] = {}
    ihdr: dict[str, int] | None = None

    while offset < len(data):
        if offset + 8 > len(data):
            raise PngError("truncated chunk header")
        length = struct.unpack(">I", data[offset : offset + 4])[0]
        chunk_type = data[offset + 4 : offset + 8]
        offset += 8
        chunk_data = data[offset : offset + length]
        offset += length
        if offset + 4 > len(data):
            raise PngError("truncated chunk crc")
        offset += 4

        chunks.setdefault(chunk_type, []).append(chunk_data)
        if chunk_type == b"IHDR":
            if length != 13:
                raise PngError("invalid IHDR length")
            width, height, bit_depth, color_type, compression, filter_method, interlace = struct.unpack(
                ">IIBBBBB", chunk_data
            )
            ihdr = {
                "width": width,
                "height": height,
                "bit_depth": bit_depth,
                "color_type": color_type,
                "compression": compression,
                "filter_method": filter_method,
                "interlace": interlace,
            }
        if chunk_type == b"IEND":
            break

    if ihdr is None:
        raise PngError("missing IHDR")
    return ihdr, chunks


def has_alpha_channel(ihdr: dict[str, int], chunks: dict[bytes, list[bytes]]) -> bool:
    return ihdr["color_type"] in (4, 6) or b"tRNS" in chunks


def paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa = abs(p - a)
    pb = abs(p - b)
    pc = abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def bytes_per_pixel(color_type: int, bit_depth: int) -> int:
    if bit_depth != 8:
        raise PngError("border transparency check supports only 8-bit PNGs")
    channels_by_type = {
        0: 1,
        2: 3,
        3: 1,
        4: 2,
        6: 4,
    }
    if color_type not in channels_by_type:
        raise PngError(f"unsupported PNG color type: {color_type}")
    return channels_by_type[color_type]


def unfilter_scanlines(ihdr: dict[str, int], chunks: dict[bytes, list[bytes]]) -> list[bytes]:
    if ihdr["interlace"] != 0:
        raise PngError("border transparency check does not support interlaced PNGs")

    width = ihdr["width"]
    height = ihdr["height"]
    color_type = ihdr["color_type"]
    bit_depth = ihdr["bit_depth"]
    bpp = bytes_per_pixel(color_type, bit_depth)
    row_len = width * bpp
    compressed = b"".join(chunks.get(b"IDAT", []))
    if not compressed:
        raise PngError("missing IDAT")
    raw = zlib.decompress(compressed)
    expected = height * (row_len + 1)
    if len(raw) < expected:
        raise PngError("decompressed image data is shorter than expected")

    rows: list[bytes] = []
    previous = bytearray(row_len)
    offset = 0

    for _ in range(height):
        filter_type = raw[offset]
        offset += 1
        source = raw[offset : offset + row_len]
        offset += row_len
        row = bytearray(row_len)

        for i, value in enumerate(source):
            left = row[i - bpp] if i >= bpp else 0
            up = previous[i]
            up_left = previous[i - bpp] if i >= bpp else 0
            if filter_type == 0:
                row[i] = value
            elif filter_type == 1:
                row[i] = (value + left) & 0xFF
            elif filter_type == 2:
                row[i] = (value + up) & 0xFF
            elif filter_type == 3:
                row[i] = (value + ((left + up) // 2)) & 0xFF
            elif filter_type == 4:
                row[i] = (value + paeth(left, up, up_left)) & 0xFF
            else:
                raise PngError(f"unsupported PNG filter type: {filter_type}")

        rows.append(bytes(row))
        previous = row

    return rows


def transparent_key(chunks: dict[bytes, list[bytes]], color_type: int) -> tuple[int, ...] | None:
    values = chunks.get(b"tRNS")
    if not values:
        return None
    data = values[0]
    if color_type == 0 and len(data) >= 2:
        return (struct.unpack(">H", data[:2])[0],)
    if color_type == 2 and len(data) >= 6:
        return struct.unpack(">HHH", data[:6])
    return None


def palette_alphas(chunks: dict[bytes, list[bytes]]) -> bytes:
    values = chunks.get(b"tRNS")
    return values[0] if values else b""


def alpha_at(
    row: bytes,
    x: int,
    color_type: int,
    chunks: dict[bytes, list[bytes]],
) -> int:
    if color_type == 6:
        return row[(x * 4) + 3]
    if color_type == 4:
        return row[(x * 2) + 1]
    if color_type == 3:
        index = row[x]
        alphas = palette_alphas(chunks)
        return alphas[index] if index < len(alphas) else 255
    if color_type == 2:
        key = transparent_key(chunks, color_type)
        rgb = tuple(row[(x * 3) + i] for i in range(3))
        return 0 if key and rgb == key else 255
    if color_type == 0:
        key = transparent_key(chunks, color_type)
        gray = row[x]
        return 0 if key and (gray,) == key else 255
    return 255


def border_alpha_max(ihdr: dict[str, int], chunks: dict[bytes, list[bytes]]) -> int:
    rows = unfilter_scanlines(ihdr, chunks)
    width = ihdr["width"]
    height = ihdr["height"]
    color_type = ihdr["color_type"]
    max_alpha = 0

    for y, row in enumerate(rows):
        for x in range(width):
            if y not in (0, height - 1) and x not in (0, width - 1):
                continue
            max_alpha = max(max_alpha, alpha_at(row, x, color_type, chunks))
    return max_alpha


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect PNG game asset mechanics.")
    parser.add_argument("--input", required=True, type=Path, help="PNG file to inspect")
    parser.add_argument("--grid", type=parse_grid, help="Spritesheet grid as COLUMNSxROWS")
    parser.add_argument("--require-alpha", action="store_true", help="Fail when the PNG has no alpha support")
    parser.add_argument(
        "--border-transparent",
        action="store_true",
        help="Fail when any border pixel alpha is above the threshold",
    )
    parser.add_argument(
        "--alpha-threshold",
        type=int,
        default=0,
        help="Allowed maximum alpha for transparent border checks, default 0",
    )
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = parser.parse_args(argv)

    report: dict[str, object] = {
        "input": str(args.input),
        "ok": True,
        "errors": [],
        "warnings": [],
        "checks": {},
    }

    try:
        ihdr, chunks = read_chunks(args.input)
        width = ihdr["width"]
        height = ihdr["height"]
        alpha = has_alpha_channel(ihdr, chunks)
        report["checks"] = {
            "width": width,
            "height": height,
            "bit_depth": ihdr["bit_depth"],
            "color_type": ihdr["color_type"],
            "has_alpha": alpha,
        }

        if args.require_alpha and not alpha:
            report["errors"].append("PNG does not have an alpha channel or tRNS transparency")

        if args.grid:
            columns, rows = args.grid
            grid_ok = width % columns == 0 and height % rows == 0
            report["checks"]["grid"] = {
                "columns": columns,
                "rows": rows,
                "cell_width": width // columns if width % columns == 0 else None,
                "cell_height": height // rows if height % rows == 0 else None,
                "ok": grid_ok,
            }
            if not grid_ok:
                report["errors"].append(f"image dimensions {width}x{height} are not divisible by grid {columns}x{rows}")

        if args.border_transparent:
            if not alpha:
                report["errors"].append("border transparency requested but PNG has no alpha support")
            else:
                max_alpha = border_alpha_max(ihdr, chunks)
                border_ok = max_alpha <= args.alpha_threshold
                report["checks"]["border_transparent"] = {
                    "max_border_alpha": max_alpha,
                    "threshold": args.alpha_threshold,
                    "ok": border_ok,
                }
                if not border_ok:
                    report["errors"].append(
                        f"border is not transparent: max alpha {max_alpha} exceeds threshold {args.alpha_threshold}"
                    )

    except (OSError, PngError, zlib.error, struct.error) as exc:
        report["errors"].append(str(exc))

    report["ok"] = not report["errors"]

    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        checks = report.get("checks", {})
        print(f"Input: {report['input']}")
        if checks:
            print(f"Size: {checks.get('width')}x{checks.get('height')}")
            print(f"Bit depth: {checks.get('bit_depth')}")
            print(f"Color type: {checks.get('color_type')}")
            print(f"Alpha support: {checks.get('has_alpha')}")
            if "grid" in checks:
                grid = checks["grid"]
                print(
                    "Grid: "
                    f"{grid['columns']}x{grid['rows']} "
                    f"cell={grid['cell_width']}x{grid['cell_height']} "
                    f"ok={grid['ok']}"
                )
            if "border_transparent" in checks:
                border = checks["border_transparent"]
                print(
                    "Border transparent: "
                    f"max_alpha={border['max_border_alpha']} "
                    f"threshold={border['threshold']} "
                    f"ok={border['ok']}"
                )
        for warning in report["warnings"]:
            print(f"WARN: {warning}")
        for error in report["errors"]:
            print(f"FAIL: {error}")
        print("PASS" if report["ok"] else "FAIL")

    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
