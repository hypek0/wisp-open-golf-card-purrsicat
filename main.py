# Render a storybook golf scorecard badge for the make.fun entry.
from PIL import Image, ImageDraw, ImageFont
import math
import os

S = 3072
im = Image.new("RGB", (S, S), "#174c3b")
d = ImageDraw.Draw(im)

def font(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(path, size=size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)

def ellipse(box, fill, outline="#15382f", width=12):
    d.ellipse(box, fill=fill, outline=outline, width=max(1, width) if outline else 1)

def polygon(points, fill, outline="#15382f", width=12):
    d.polygon(points, fill=fill)
    if outline:
        d.line(points + [points[0]], fill=outline, width=max(1, width), joint="curve")

def thick_line(points, fill, width):
    d.line(points, fill=fill, width=width, joint="curve")
    r = width // 2
    for x, y in (points[0], points[-1]):
        d.ellipse((x-r, y-r, x+r, y+r), fill=fill)

def rounded(box, radius, fill, outline="#15382f", width=12):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=max(1, width))

def curve(points, fill, width):
    # Smooth cubic segments sampled into a continuous, rounded path.
    coords=[]
    for i in range(0, len(points)-1, 3):
        p0, p1, p2, p3 = points[i:i+4]
        for j in range(25):
            t=j/24
            u=1-t
            coords.append((int(u**3*p0[0]+3*u*u*t*p1[0]+3*u*t*t*p2[0]+t**3*p3[0]), int(u**3*p0[1]+3*u*u*t*p1[1]+3*u*t*t*p2[1]+t**3*p3[1])))
    thick_line(coords, fill, width)

def centered(text, xy, fnt, fill, stroke_width=0, stroke_fill="#173b31"):
    box=d.textbbox((0,0), text, font=fnt, stroke_width=stroke_width)
    w,h=box[2]-box[0],box[3]-box[1]
    d.text((int(xy[0]-w/2-box[0]), int(xy[1]-h/2-box[1])), text, font=fnt, fill=fill,
           stroke_width=stroke_width, stroke_fill=stroke_fill)

# Layered twilight fairway, framed with a generous safe margin.
d.rectangle((0,0,S,S), fill="#174c3b")
for box, color in [((160,160,2912,2912),"#226047"),((205,205,2867,2867),"#2b7050")]:
    d.rounded_rectangle(box, radius=190, fill=color)
# Rolling hills and soft moonlit sky glow.
ellipse((210,260,920,970),"#327a58",None,1)
ellipse((2130,210,2850,900),"#3a805c",None,1)
ellipse((2420,285,2630,495),"#f3d98e",None,1)
ellipse((2460,250,2660,450),"#3a805c",None,1)
# Tiny stars.
for x,y,r in [(520,360,15),(1180,290,11),(1980,430,13),(2750,650,12),(350,860,10),(1570,410,9)]:
    ellipse((x-r,y-r,x+r,y+r),"#f6df9e",None,1)

# Winding pale fairway ribbon in the background behind the card.
curve([(320,2380),(470,2190),(820,2250),(1040,2040),(1250,1830),(1430,1980),(1560,2110),(1760,2200),(1950,2010),(2100,1850),(2320,1920),(2500,1730),(2680,1540)],"#d8d7a6",170)
curve([(320,2380),(470,2190),(820,2250),(1040,2040),(1250,1830),(1430,1980),(1560,2110),(1760,2200),(1950,2010),(2100,1850),(2320,1920),(2500,1730),(2680,1540)],"#f0e5b7",125)

# Five little flag pins along the visible fairway.
pins=[(520,2222),(1010,2060),(1470,2050),(1975,1992),(2500,1745)]
for i,(x,y) in enumerate(pins,1):
    thick_line([(x,y),(x,y-210)],"#fff1c7",18)
    polygon([(x+5,y-210),(x+145,y-170),(x+5,y-125)],"#e7b951", "#15382f",8)
    ellipse((x-18,y-18,x+18,y+18),"#fff1c7",None,1)

# Card shadow and cream card.
rounded((455,415,2617,2475),90,"#103c31",None,1)
rounded((405,355,2567,2415),90,"#f7efd9","#173b31",24)
rounded((455,405,2517,2365),62,"#fff9e9","#d7b866",12)
# Header ribbon.
rounded((535,465,2437,735),48,"#23634a","#173b31",14)
centered("THE WISP OPEN",(1486,598),font(132),"#fff4d6",2)
centered("Purrsicat",(1486,865),font(112),"#173b31")
# Gold divider and small golf-ball ornament.
thick_line([(665,965),(2307,965)],"#d3ae55",10)
ellipse((1442,940,1530,1028),"#f3dfad","#173b31",8)
for dx,dy in [(-18,-12),(12,-18),(-5,16),(22,13)]: ellipse((1486+dx-4,984+dy-4,1486+dx+4,984+dy+4),"#b7995e",None,1)

# Scorecard grid, set generously for legibility.
left,right=600,2372
top,bottom=1085,1940
rounded((left,top,right,bottom),34,"#f7efd9","#b69a60",8)
headers=[("HOLE",780),("CHALLENGE",1420),("BYTES",2180)]
rounded((left+8,top+8,right-8,top+128),26,"#dce8d2",None,1)
for label,x in headers: centered(label,(x,top+68),font(45),"#295b46")
rows=[("1","sum","118"),("2","fizz","220"),("3","letters","225"),("4","say","246"),("5","roman","449")]
row_h=142
for idx,(hole,challenge,count) in enumerate(rows):
    cy=top+128+row_h*idx+row_h//2
    if idx%2==1: d.rectangle((left+12,top+128+row_h*idx,right-12,top+128+row_h*(idx+1)),fill="#fbf5e6")
    if idx:
        thick_line([(left+38,top+128+row_h*idx),(right-38,top+128+row_h*idx)],"#d9cda9",4)
    centered(hole,(780,cy),font(68),"#173b31")
    centered(challenge,(1420,cy),font(64),"#173b31")
    centered(count,(2180,cy),font(68),"#173b31")

# Footer band on the card, all words kept inside its margins.
rounded((590,2040,2382,2265),42,"#23634a","#173b31",12)
centered("5 holes solved - 1,258 bytes total",(1486,2152),font(57),"#fff4d6")

# A charming teal wisp peeks beside the card, holding a pencil.
# Soft halo.
ellipse((2520,850,2885,1260),"#65d1c0",None,1)
ellipse((2550,885,2850,1225),"#9be9d7",None,1)
# Ghost body with a tapered, gently scalloped base.
d.ellipse((2570,900,2825,1170),fill="#5ac6b6",outline="#15382f",width=14)
polygon([(2584,1074),(2562,1160),(2612,1138),(2652,1180),(2695,1144),(2735,1176),(2777,1124),(2810,1145),(2802,1064)],"#5ac6b6","#15382f",12)
ellipse((2620,990,2655,1035),"#173b31",None,1)
ellipse((2738,990,2773,1035),"#173b31",None,1)
ellipse((2627,995,2636,1005),"#fff9e9",None,1)
ellipse((2745,995,2754,1005),"#fff9e9",None,1)
# pencil angled down toward an open note area, clear of the card text.
thick_line([(2605,1120),(2485,1275)],"#d7a84c",30)
thick_line([(2605,1120),(2485,1275)],"#f5d47c",16)
polygon([(2485,1275),(2470,1305),(2510,1285)],"#e9d4aa","#15382f",5)
ellipse((2582,1098,2625,1141),"#fff1c7","#15382f",6)

# Small foreground grasses and flower dots add depth without covering the card.
for x,y in [(270,2590),(330,2555),(2760,2590),(2820,2550),(340,1110),(2790,1370)]:
    thick_line([(x,y),(x-18,y-85)],"#9bc77b",12)
    thick_line([(x,y),(x+22,y-64)],"#9bc77b",10)
for x,y in [(310,2510),(2780,2500),(285,1040)]: ellipse((x-9,y-9,x+9,y+9),"#f1d780",None,1)

# Crisp double frame completes the storybook badge composition.
d.rounded_rectangle((160,160,2912,2912),radius=190,outline="#e1bd68",width=18)
d.rounded_rectangle((190,190,2882,2882),radius=174,outline="#123d32",width=10)

os.makedirs("/output",exist_ok=True)
im.resize((1024,1024),Image.LANCZOS).save("/output/entry.png")
