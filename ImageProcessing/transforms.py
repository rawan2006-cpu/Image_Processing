from PIL import Image
import math


def translate(img, tx, ty):
    w, h = img.size
    out = Image.new("RGB", (w, h), (0, 0, 0))
    src, dst = img.load(), out.load()

    for y in range(h):
        for x in range(w):
            nx, ny = x + tx, y + ty
            if 0 <= nx < w and 0 <= ny < h:
                dst[nx, ny] = src[x, y]

    return out


def scale(img, sx, sy):
    w, h = img.size
    nw, nh = int(w * sx), int(h * sy)
    out = Image.new("RGB", (nw, nh), (0, 0, 0))
    src, dst = img.load(), out.load()

    for y in range(nh):
        for x in range(nw):
            sx0 = min(int(x / sx), w - 1)
            sy0 = min(int(y / sy), h - 1)
            dst[x, y] = src[sx0, sy0]

    return out


def rotate(img, angle):
    w, h = img.size
    out = Image.new("RGB", (w, h), (0, 0, 0))
    src, dst = img.load(), out.load()

    cx, cy = w // 2, h // 2
    rad = math.radians(angle)

    for y in range(h):
        for x in range(w):
            tx, ty = x - cx, y - cy
            sx = int(tx * math.cos(rad) + ty * math.sin(rad) + cx)
            sy = int(-tx * math.sin(rad) + ty * math.cos(rad) + cy)

            if 0 <= sx < w and 0 <= sy < h:
                dst[x, y] = src[sx, sy]

    return out


def shear_x(img, k):
    w, h = img.size
    out = Image.new("RGB", (w, h), (0, 0, 0))
    src, dst = img.load(), out.load()

    for y in range(h):
        for x in range(w):
            nx = int(x + k * y)
            if 0 <= nx < w:
                dst[nx, y] = src[x, y]

    return out


def shear_y(img, k):
    w, h = img.size
    out = Image.new("RGB", (w, h), (0, 0, 0))
    src, dst = img.load(), out.load()

    for y in range(h):
        for x in range(w):
            ny = int(y + k * x)
            if 0 <= ny < h:
                dst[x, ny] = src[x, y]

    return out
