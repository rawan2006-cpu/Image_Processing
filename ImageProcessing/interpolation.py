from PIL import Image


def resize_nearest(img, nw, nh):
    """
    Resize image using Nearest-Neighbor Interpolation
    """
    w, h = img.size
    out = Image.new("RGB", (nw, nh))

    src = img.load()
    dst = out.load()

    for y in range(nh):
        for x in range(nw):
            sx = int(x * w / nw)
            sy = int(y * h / nh)
            dst[x, y] = src[sx, sy]

    return out


def resize_bilinear(img, nw, nh):
    """
    Resize image using Bilinear Interpolation
    """
    w, h = img.size
    out = Image.new("RGB", (nw, nh))

    src = img.load()
    dst = out.load()

    for y in range(nh):
        for x in range(nw):
            gx = x * (w - 1) / nw
            gy = y * (h - 1) / nh

            x1, y1 = int(gx), int(gy)
            x2, y2 = min(x1 + 1, w - 1), min(y1 + 1, h - 1)

            dx = gx - x1
            dy = gy - y1

            r = g = b = 0

            for (xx, yy, wgt) in [
                (x1, y1, (1 - dx) * (1 - dy)),
                (x2, y1, dx * (1 - dy)),
                (x1, y2, (1 - dx) * dy),
                (x2, y2, dx * dy)
            ]:
                pr, pg, pb = src[xx, yy]
                r += pr * wgt
                g += pg * wgt
                b += pb * wgt

            dst[x, y] = (int(r), int(g), int(b))

    return out
