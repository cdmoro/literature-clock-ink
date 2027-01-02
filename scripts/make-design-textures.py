"""Create original, transparent line art for the clock's background and frames."""
from pathlib import Path
import math
import random
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "textures"
W, H, SCALE = 760, 1024, 2


class Canvas:
    def __init__(self):
        self.image = Image.new("RGBA", (W * SCALE, H * SCALE))
        self.draw = ImageDraw.Draw(self.image)

    def line(self, points, width=1):
        self.draw.line([(round(x*SCALE), round(y*SCALE)) for x, y in points],
                       fill=(0, 0, 0, 255), width=max(1, round(width*SCALE)), joint="curve")

    def ellipse(self, box, width=1):
        self.draw.ellipse(tuple(round(v*SCALE) for v in box), outline=(0, 0, 0, 255),
                          width=max(1, round(width*SCALE)))

    def dot(self, x, y, r):
        self.draw.ellipse(tuple(round(v*SCALE) for v in (x-r, y-r, x+r, y+r)), fill=(0, 0, 0, 255))

    def save(self, name):
        self.image.resize((W, H), Image.Resampling.LANCZOS).save(OUT / (name + ".png"), optimize=True)


def curve(canvas, a, b, c, d, width=1):
    points = []
    for i in range(41):
        t = i/40
        points.append(tuple((1-t)**3*a[k] + 3*(1-t)**2*t*b[k] +
                            3*(1-t)*t*t*c[k] + t**3*d[k] for k in (0, 1)))
    canvas.line(points, width)


def leaf(canvas, x, y, angle, length, breadth, width=.9):
    dx, dy = math.cos(angle), math.sin(angle)
    def point(t, side):
        return x + dx*length*t - dy*breadth*side, y + dy*length*t + dx*breadth*side
    curve(canvas, point(0,0), point(.25,1), point(.75,1), point(1,0), width)
    curve(canvas, point(0,0), point(.25,-1), point(.75,-1), point(1,0), width)
    canvas.line([point(0,0), point(.85,0)], width*.65)


def paper_texture():
    """Periodic multiscale grain. Every noise layer wraps on both axes."""
    size = 128
    rng = random.Random(37)
    def noise(cols, rows, diagonal=False):
        grid = [[rng.uniform(-1, 1) for _ in range(cols)] for _ in range(rows)]
        values = []
        for y in range(size):
            gy = y * rows / size
            iy, fy = int(gy), gy % 1
            fy = fy*fy*(3-2*fy)
            for x in range(size):
                gx = ((x+y) % size if diagonal else x) * cols / size
                ix, fx = int(gx), gx % 1
                fx = fx*fx*(3-2*fx)
                a = grid[iy % rows][ix % cols]*(1-fx) + grid[iy % rows][(ix+1) % cols]*fx
                b = grid[(iy+1) % rows][ix % cols]*(1-fx) + grid[(iy+1) % rows][(ix+1) % cols]*fx
                values.append(a*(1-fy)+b*fy)
        return values
    broad = noise(16, 16)
    pulp = noise(64, 96)
    fine = noise(128, 256, True)
    grain = [rng.uniform(-1, 1) for _ in range(size*size)]
    height = [broad[i]*.18 + pulp[i]*.42 + fine[i]*.32 + grain[i]*.18
              for i in range(size*size)]
    pixels = []
    for y in range(size):
        for x in range(size):
            i = y*size+x
            relief = height[i] - height[((y-1) % size)*size + (x-1) % size]
            pixels.append(max(0, min(255, round(125 + 105*height[i] + 42*relief))))
    # A small, quantized grayscale tile is enough: the renderer uses only its
    # alpha-like intensity and repeats it across the screen.
    alpha = Image.new("L", (size, size))
    alpha.putdata([round(value / 16) * 16 for value in pixels])
    alpha.save(OUT / "paper.png", optimize=True)


def make():
    OUT.mkdir(parents=True, exist_ok=True)
    paper_texture()
    dots = Canvas()
    for y in range(9, H, 18):
        for x in range(9, W, 18):
            dots.dot(x, y, .95)
    dots.save("dots")
    lines = Canvas()
    for y in range(14, H, 14):
        lines.line([(0,y),(W,y)], .75)
    lines.save("lines")

    botanical = Canvas()
    # Long stems and paired leaves along the page edges.
    for side in (0, 1):
        def mirror(x):
            return x if side == 0 else W-x
        for start in (220, 555, 890, 1225):
            curve(botanical, (mirror(5),start+100), (mirror(65),start+15),
                  (mirror(30),start-75), (mirror(92),start-135), 1.3)
            for i in range(7):
                x = 22 + i*8
                y = start + 72 - i*28
                angle = -1.2 + (-1 if i%2 else 1)*.82
                if side: angle = math.pi-angle
                leaf(botanical, mirror(x), y, angle, 27+(i%3)*5, 7)
    botanical.save("botanical")

    waves = Canvas()
    for y in range(-20, H+50, 45):
        for x in range(-50, W+60, 90):
            cx = x + (45 if (y//45)%2 else 0)
            for r in (12, 20, 28, 36, 44):
                pts = [(cx+r*math.cos(math.pi+i*math.pi/60), y+r*math.sin(math.pi+i*math.pi/60))
                       for i in range(61)]
                waves.line(pts, .85)
    waves.save("waves")

    landscape = Canvas()
    landscape.ellipse((510,60,620,170), 1.4)
    for y in (178,185,194):
        landscape.line([(485,y),(660,y)], .7)
    for layer in range(7):
        base = 225 + layer*34
        points = [(x, base + 18*math.sin(x/85 + layer*.7) + 11*math.sin(x/39+layer))
                  for x in range(0,W+1,3)]
        landscape.line(points, 1)
    for layer in range(7):
        base = 820 + layer*29
        landscape.line([(x,base + 23*math.sin(x/95+layer*.6) + 8*math.sin(x/37))
                        for x in range(0,W+1,3)], 1)
    for x, y, size in [(34,844,49),(60,852,35),(690,859,60),(724,870,42),(661,854,32)]:
        landscape.line([(x,y-size),(x,y)], 1.4)
        for j in range(1,7):
            yy = y-size + j*size/7
            half = j*size/24
            landscape.line([(x-half,yy+size/12),(x,yy),(x+half,yy+size/12)], 1)
    landscape.save("landscape")

    ornament = Canvas()
    # Symmetric flourishes in the four corners, connected by a fine rule.
    ornament.line([(38,22),(W-38,22)], 1)
    ornament.line([(38,H-22),(W-38,H-22)], 1)
    ornament.line([(22,38),(22,H-38)], 1)
    ornament.line([(W-22,38),(W-22,H-38)], 1)
    for sx in (1,-1):
        for sy in (1,-1):
            def p(x,y):
                return (x if sx == 1 else W-x, y if sy == 1 else H-y)
            curve(ornament,p(22,55),p(18,20),p(58,18),p(58,34),1.4)
            curve(ornament,p(58,34),p(58,47),p(40,47),p(40,35),1.2)
            curve(ornament,p(35,58),p(64,59),p(54,32),p(78,28),1.1)
            curve(ornament,p(58,35),p(75,13),p(88,38),p(101,22),1.1)
            leaf(ornament,*p(32,64), -math.pi/2 if sy == 1 else math.pi/2, 13, 4)
    ornament.save("ornament")

    deco = Canvas()
    for inset in (20,26):
        deco.line([(inset+30,inset),(W-inset-30,inset),(W-inset,inset+30),
                   (W-inset,H-inset-30),(W-inset-30,H-inset),(inset+30,H-inset),
                   (inset,H-inset-30),(inset,inset+30),(inset+30,inset)], 1)
    for sx in (1,-1):
        for sy in (1,-1):
            def p(x,y):
                return (x if sx == 1 else W-x, y if sy == 1 else H-y)
            for n in range(5):
                deco.line([p(30+n*5,64),p(30+n*5,42+n*3),p(64,30+n*5)], .9)
    deco.save("deco")


if __name__ == "__main__":
    make()
