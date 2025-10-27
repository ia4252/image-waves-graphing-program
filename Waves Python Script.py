from PIL.Image import open
from PIL.ImageOps import grayscale
import matplotlib.pyplot as PLT

def add_sync(x0, l, Xvals, Yvals):

    Xvals.append(x0)
    Yvals.append(0)

    Xvals.append(x0+1)
    Yvals.append(0)

    Xvals.append(x0+1)
    Yvals.append(-255)

    Xvals.append(x0+l+1)
    Yvals.append(-255)

    Xvals.append(x0+l+1)
    Yvals.append(0)

    Xvals.append(x0+l+2)
    Yvals.append(0)

def rowcol(x, cols, half_pixels):
    odd = 0
    if x >= half_pixels:
        odd = 1
        x -= half_pixels
    qi, r = divmod(x, cols)
    return (2*qi + odd, r)

image = grayscale(open("imgs/input.jpg"))
image.show()
Xvals = []
Yvals = []
rows, cols = image.size
hsynclen = 3
vsynclen = 50
for x in range ((cols + hsynclen + 3) * rows + 2*(vsynclen + 3)):
    row, col = rowcol(x, cols+hsynclen+3, (cols+hsynclen+3)*(rows - rows//2)+vsynclen+3)
    if(col>=cols):
        if col == cols and row < rows-2:
            add_sync(x, hsynclen, Xvals, Yvals)
    elif(row>=rows):
        if col == 0:
            add_sync(x, vsynclen, Xvals, Yvals)
    else:
        Yvals.append(image.getpixel((row, col)))
        Xvals.append(x)


keys = ""
zoom_num = 1
coords = [rows/2, cols/2]

def mouse_event(event):
    global coords
    if event.xdata is None:
        return
    row, col = rowcol(event.xdata, cols+hsynclen+3, (cols+hsynclen+3)*(rows - rows//2)+vsynclen+3)
    row = min(row, rows-1)
    col = min(col, cols-1)
    print(row, col)
    coords = [row, col]

def on_press(event):
    global keys, zoom_num, coords
    if str(event.key) == 'enter':
        if keys != "":
            zoom_num = int(keys)
        img = zoom_at(image, coords[0], coords[1], zoom_num)
        print("Cleared")
        keys = ""
        img.show()
    elif str(event.key) == 'escape':
        print("Cleared")
        keys = ""
    elif str(event.key) == "shift":
        keys = keys[:-1]
        print(keys)
    elif str(event.key) == "`":
        zoom_num = 1
        keys = ""
        coords = [rows/2, cols/2]
        print("Reset")
    elif str(event.key).isnumeric():
        keys += event.key
        print(keys)

fig = PLT.figure()
cid = fig.canvas.mpl_connect('button_press_event', mouse_event)
fig.canvas.mpl_connect('key_press_event', on_press)
PLT.plot(Xvals, Yvals)
def zoom_at(img, x, y, zoom):
    w, h = img.size
    zoom2 = zoom * 2
    img = img.crop((x - w / zoom2, y - h / zoom2,
                    x + w / zoom2, y + h / zoom2))
    return img.resize((w, h))

PLT.show()


