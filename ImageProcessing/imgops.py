from PIL import Image, ImageOps, ImageStat

def to_grayscale(img):
    """Return a grayscale version of the input image"""
    gray = ImageOps.grayscale(img)
    return gray.convert("RGB")  # convert to RGB for display consistency

def to_binary(img):
    """
    Convert image to binary using average pixel intensity.
    Returns the binary image and a text info string.
    """
    gray = ImageOps.grayscale(img)
    stat = ImageStat.Stat(gray)
    avg_thresh = int(round(stat.mean[0]))

    # Compute binary image
    bin_img = gray.point(lambda p: 255 if p >= avg_thresh else 0, mode='1')
    bin_display = bin_img.convert('L').convert('RGB')

    # Evaluation: compare to Otsu threshold
    hist = gray.histogram()
    total = sum(hist)
    sum_total = sum(i * hist[i] for i in range(256))
    sumB, wB, max_var, otsu_thresh = 0, 0, 0, 0
    for t in range(256):
        wB += hist[t]
        if wB == 0: continue
        wF = total - wB
        if wF == 0: break
        sumB += t * hist[t]
        mB = sumB / wB
        mF = (sum_total - sumB) / wF
        var_between = wB * wF * (mB - mF) ** 2
        if var_between > max_var:
            max_var = var_between
            otsu_thresh = t

    evaluation = 'Good' if abs(avg_thresh - otsu_thresh) <= 10 else 'Not optimal'
    info_text = (
        f"Binary image - Avg threshold: {avg_thresh}, Otsu: {otsu_thresh}\n"
        f"Evaluation: {evaluation}\nResolution: {gray.width}x{gray.height}"
    )
    return bin_display, info_text
