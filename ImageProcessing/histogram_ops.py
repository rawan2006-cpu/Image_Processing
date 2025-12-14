from PIL import Image


def compute_histogram(gray):
    hist=[0]*256
    for p in gray.getdata(): hist[p]+=1
    return hist


def histogram_equalization(gray):
    hist=compute_histogram(gray)
    total=sum(hist)
    cdf=[]; c=0
    for h in hist:
      c+=h; cdf.append(c)
    lut=[int((cdf[i]-cdf[0])/(total-cdf[0])*255) for i in range(256)]
    return gray.point(lut)