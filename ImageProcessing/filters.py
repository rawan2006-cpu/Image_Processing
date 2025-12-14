from PIL import Image
import math


def gaussian_filter(img, k=19, sigma=3):
    w,h = img.size
    r = k//2
    out = Image.new("RGB", (w,h))
    p,o = img.load(), out.load()
    kernel=[]; s=0
    for y in range(-r,r+1):
        row=[]
        for x in range(-r,r+1):
            val=math.exp(-(x*x+y*y)/(2*sigma*sigma))
            row.append(val); s+=val
        kernel.append(row)
    for y in range(r,h-r):
        for x in range(r,w-r):
            r0=g0=b0=0
            for ky in range(k):
                for kx in range(k):
                    pr,pg,pb=p[x+kx-r,y+ky-r]
                    wgt=kernel[ky][kx]/s
                    r0+=pr*wgt; g0+=pg*wgt; b0+=pb*wgt
        o[x,y]=(int(r0),int(g0),int(b0))
    return out


def median_filter(img, k=7):
    w,h=img.size; r=k//2
    out=Image.new("RGB",(w,h))
    p,o=img.load(),out.load()
    for y in range(r,h-r):
        for x in range(r,w-r):
         neigh=[p[x+dx,y+dy] for dx in range(-r,r+1) for dy in range(-r,r+1)]
         o[x,y]=tuple(sorted(c)[len(c)//2] for c in zip(*neigh))
    return out


def sobel_filter(img):
    gx=[[-1,0,1],[-2,0,2],[-1,0,1]]
    gy=[[1,2,1],[0,0,0],[-1,-2,-1]]
    gray=img.convert("L")
    w,h=gray.size
    out=Image.new("L",(w,h))
    p,o=gray.load(),out.load()
    for y in range(1,h-1):
        for x in range(1,w-1):
            sx=sy=0
            for j in range(3):
                for i in range(3):
                    sx+=p[x+i-1,y+j-1]*gx[j][i]
                    sy+=p[x+i-1,y+j-1]*gy[j][i]
            o[x,y]=min(255,int(math.sqrt(sx*sx+sy*sy)))
    return out.convert("RGB")