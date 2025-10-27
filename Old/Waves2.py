from PIL.Image import open, new
from PIL.ImageColor import getrgb
from PIL.ImageOps import grayscale
import matplotlib.pyplot as PLT
from matplotlib.backend_bases import MouseButton
import numpy as np
import math

image = open("./imgs/images.jpeg")
image.show()
data2 = []
data1 = []
for x in range(1):
    data2 + [0, -255]
    if x == 0:
        data1 + [-0.5, -0.5 +0.5/(image.size[0]+3)]
    else:
        data1 + [138 + 0.5/image.size[0]+3, 138.5]

for j in range(x, image.size[1], 2):
    data2.append(-255)
    data2.append(0)
    data1.append(j)
    data1.append(j + 1 / (image.size[0] + 3))
    for i in range(image.size[0]):
        data2.append(image.getpixel((i, j))[0])
        data1.append(j + (i+2)/(image.size[0]+3))

    data2.append(0)
    data1.append(j + (i+3)/(image.size[0]+3))
print(data1)
def mouse_event(event):
    data3 = event.xdata
    frac, whole = math.modf(data3)
    coord = (frac * image.size[0] + 3) - 2
    coord -= 3
    print(coord, data3, event.ydata)
    if event.ydata < 0:
        return
    if frac == 0:
        return
    if frac == image.size[0]-2/image.size[0]-3:
        return
    if coord >= 0:
        if coord < image.size[0]:
            img = zoom_at(image, coord, whole, 100)
            img.show()


fig = PLT.figure()
cid = fig.canvas.mpl_connect('button_press_event', mouse_event)
PLT.plot(data1, data2)
def zoom_at(img, x, y, zoom):
    w, h = img.size
    zoom2 = zoom * 2
    img = img.crop((x - w / zoom2, y - h / zoom2,
                    x + w / zoom2, y + h / zoom2))
    return img.resize((w, h))
PLT.show()