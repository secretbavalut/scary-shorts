"""Small drawing + render + sound kit for vertical horror Shorts (1080x1920, 30 fps)."""
import math, os, subprocess, sys
import numpy as np, cv2, cairocffi as cairo

W, H, FPS = 1080, 1920, 30
MX, MY = 60, 106                      # spare border so camera moves never show an edge
CW, CH = W + 2 * MX, H + 2 * MY
rng = np.random.default_rng(7)

def smooth(a, b, t):
    t = min(1, max(0, (t - a) / (b - a))) if b != a else float(t >= a)
    return t * t * (3 - 2 * t)

def lerp(a, b, k): return a + (b - a) * k
def rgb(h, a=1.0):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4)) + (a,)

# ---------- canvas ----------
class Canvas:
    """cairo context over a BGR(A) numpy buffer. Scene coords: 0..1080 x 0..1920."""
    def __init__(self, base=None):
        self.buf = np.zeros((CH, CW, 4), np.uint8) if base is None else base.copy()
        self.s = cairo.ImageSurface.create_for_data(memoryview(self.buf.reshape(-1)), cairo.FORMAT_ARGB32, CW, CH, CW * 4)
        self.c = cairo.Context(self.s); self.c.translate(MX, MY)
    def done(self): self.s.flush(); return self.buf

def fill(c, col, a=1): c.set_source_rgba(*rgb(col, a)); c.fill()
def rect(c, x, y, w, h, col, a=1): c.rectangle(x, y, w, h); fill(c, col, a)
def vgrad(c, x, y, w, h, stops):
    g = cairo.LinearGradient(0, y, 0, y + h)
    for o, col, a in stops: g.add_color_stop_rgba(o, *rgb(col, a))
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()
def glow(c, x, y, r, col, a=1, sy=1):
    c.save(); c.translate(x, y); c.scale(1, sy)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, r)
    g.add_color_stop_rgba(0, *rgb(col, a)); g.add_color_stop_rgba(.45, *rgb(col, a * .35)); g.add_color_stop_rgba(1, *rgb(col, 0))
    c.set_source(g); c.rectangle(-r, -r, 2 * r, 2 * r); c.fill(); c.restore()

def text(c, s, x, y, size, font='HorrorText', col='#efe6d2', a=1, align='c'):
    c.select_font_face(font); c.set_font_size(size)
    e = c.text_extents(s); w = e[4]
    c.move_to(x - (w / 2 if align == 'c' else 0), y); c.set_source_rgba(*rgb(col, a)); c.show_text(s)
    return w

# ---------- people ----------
def limb(c, pts, widths, col):
    """tapered smooth limb through points"""
    P = []
    n = len(pts)
    for i in range(n - 1):
        p0, p1, p2, p3 = pts[max(0, i-1)], pts[i], pts[i+1], pts[min(n-1, i+2)]
        for k in range(14):
            t = k / 14
            f = lambda j: .5 * (2*p1[j] + (p2[j]-p0[j])*t + (2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t*t + (3*p1[j]-p0[j]-3*p2[j]+p3[j])*t**3)
            P.append((f(0), f(1), lerp(widths[i], widths[i+1], t)))
    P.append((*pts[-1], widths[-1]))
    c.set_source_rgba(*col); c.set_line_cap(1); c.set_line_join(1)
    L, R = [], []
    for i, (x, y, w) in enumerate(P):
        a, b = P[max(0, i-1)], P[min(len(P)-1, i+1)]
        d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1
        nx, ny = -(b[1]-a[1])/d, (b[0]-a[0])/d
        L.append((x+nx*w/2, y+ny*w/2)); R.append((x-nx*w/2, y-ny*w/2))
    c.move_to(*L[0])
    for p in L[1:] + R[::-1]: c.line_to(*p)
    c.close_path(); c.fill()
    for (x, y, w) in (P[0], P[-1]): c.arc(x, y, w/2, 0, 7); c.fill()

def hand(c, x, y, s, ang, col, spread=1.0, length=1.0):
    """open palm, fingers pointing along ang (radians, 0 = up)"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(*col); c.set_line_cap(1)
    c.save(); c.scale(1, 1.15); c.arc(0, -16, 17, 0, 7); c.restore(); c.fill()
    for bx, a, l, w in ((-12, -.30, 30, 7.5), (-4.5, -.09, 37, 8), (4, .09, 35, 8), (11.5, .28, 27, 7)):
        a *= spread; l *= length
        c.set_line_width(w); c.move_to(bx, -28); c.line_to(bx + math.sin(a)*l, -28 - math.cos(a)*l); c.stroke()
    c.set_line_width(9); c.move_to(-12, -10); c.line_to(-31, -27); c.stroke()
    c.restore()

def torso(c, x, y, s, col, thin=1.0, neck=1.0, tilt=0.0):
    """head + shoulders + body, y = shoulder line; s=1 is ~200 px across the shoulders"""
    c.save(); c.translate(x, y); c.scale(s, s); c.set_source_rgba(*col)
    w = 100 * thin
    c.move_to(-24, -40*neck)
    c.curve_to(-26, -10, -w*.72, -8, -w*.92, 18); c.curve_to(-w*1.08, 40, -w*1.02, 130, -w*.86, 230)
    c.line_to(-w*.9, 1500); c.line_to(w*.9, 1500); c.line_to(w*.86, 230)
    c.curve_to(w*1.02, 130, w*1.08, 40, w*.92, 18); c.curve_to(w*.72, -8, 26, -10, 24, -40*neck)
    c.close_path(); c.fill()
    c.rectangle(-22, -60*neck, 44, 60*neck+6); c.fill()
    c.translate(0, -52*neck); c.rotate(tilt); c.translate(0, -48)
    c.move_to(0, -66); c.curve_to(40, -66, 52, -34, 48, 2); c.curve_to(45, 36, 22, 62, 0, 62)
    c.curve_to(-22, 62, -45, 36, -48, 2); c.curve_to(-52, -34, -40, -66, 0, -66); c.fill()
    c.restore()

# ---------- finishing ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
_v = 1 - .62 * np.clip((((xx - W/2) / (W*.80))**2 + ((yy - H*.46) / (H*.66))**2), 0, 1) ** 1.15
VIG = cv2.merge([(_v * 255).astype(np.uint8)] * 3)
_g = [cv2.GaussianBlur(rng.normal(0, 1, (H + 64, W + 64)).astype(np.float32), (0, 0), .8) for _ in range(4)]
GRAIN = [np.clip(128 + g / g.std() * 5, 0, 255).astype(np.uint8) for g in _g]

def camera(buf, zoom=1.0, dx=0, dy=0, rot=0, cx=W/2, cy=H/2):
    M = cv2.getRotationMatrix2D((cx + MX, cy + MY), rot, zoom)
    M[0, 2] += dx - MX; M[1, 2] += dy - MY
    return cv2.warpAffine(buf[:, :, :3], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def bloom(img, amt=.55):
    s = cv2.resize(img, (W//4, H//4), interpolation=cv2.INTER_AREA)
    s = cv2.subtract(s, (48, 48, 48, 0)); s = cv2.GaussianBlur(s, (0, 0), 14)
    return cv2.addWeighted(img, 1, cv2.resize(s, (W, H)), amt, 0)

def finish(img, f, flash=0.0, dark=0.0, vig=True):
    if vig: img = cv2.multiply(img, VIG, scale=1/255)
    k = f // 2; ox, oy = (k * 37) % 64, (k * 53) % 64
    g = cv2.merge([GRAIN[k % 4][oy:oy+H, ox:ox+W]] * 3)
    img = cv2.addWeighted(img, 1, g, 1, -128 + flash)
    if dark > 0: img = cv2.convertScaleAbs(img, alpha=1 - dark)
    return img

class Caption:
    """Narration text. Words arrive one after another; `lines` = list of strings."""
    def __init__(self, lines, start, y=330, size=86, step=.13, col='#efe6d2', x=W/2 - 20):
        self.words = []; self.step = step; self.start = start
        tmp = cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)); tmp.select_font_face('HorrorText'); tmp.set_font_size(size)
        k = 0
        for i, l in enumerate(lines):
            ws = l.split(' '); sp = tmp.text_extents(' ')[4]
            tot = sum(tmp.text_extents(w)[4] for w in ws) + sp * (len(ws) - 1)
            assert tot < 900, f'line too wide for a phone: {l} ({tot:.0f}px)'
            px = x - tot / 2
            for w in ws: self.words.append((w, px, y + i * size * 1.16, k)); k += 1; px += tmp.text_extents(w)[4] + sp
        self.size, self.col = size, col; self.bbox = (y - size, y + len(lines) * size * 1.16)
        self.cache = {}
    def layer(self, n_full):
        if n_full not in self.cache:
            cv = np.zeros((H, W, 4), np.uint8); s = cairo.ImageSurface.create_for_data(memoryview(cv.reshape(-1)), cairo.FORMAT_ARGB32, W, H, W*4); c = cairo.Context(s)
            for w, x, y, k in self.words[:n_full]: text(c, w, x, y, self.size, col=self.col, align='l')
            s.flush(); al = cv[:, :, 3]
            sh = cv2.GaussianBlur(al, (0, 0), 16); sh = cv2.max(cv2.convertScaleAbs(sh, alpha=1.5), cv2.GaussianBlur(al, (0, 0), 3))
            self.cache[n_full] = (cv, sh)
        return self.cache[n_full]
    def draw(self, img, t, out=1e9):
        """t = seconds in the scene; `out` = time to fade away"""
        a = 1 - smooth(out, out + .3, t); p = (t - self.start) / self.step
        if p <= 0 or a <= 0: return img
        n = int(p); fr = p - n; y0, y1 = max(0, int(self.bbox[0]) - 60), int(self.bbox[1]) + 40
        def put(roi, lay, k):
            cv, sh = lay; s = 255 - (sh[y0:y1].astype(np.uint16) * int(k * 190) // 255).astype(np.uint8)
            roi = cv2.multiply(roi, cv2.merge([s]*3), scale=1/255)
            inv = 255 - (cv[y0:y1, :, 3].astype(np.uint16) * int(k * 255) // 255).astype(np.uint8)
            return cv2.add(cv2.multiply(roi, cv2.merge([inv]*3), scale=1/255), cv2.convertScaleAbs(cv[y0:y1, :, :3], alpha=k))
        N = len(self.words); roi = img[y0:y1]
        A = put(roi, self.layer(min(n, N)), a) if n else roi
        if n < N: A = cv2.addWeighted(A, 1 - fr, put(roi, self.layer(n + 1), a), fr, 0)
        img[y0:y1] = A; return img

class Rain:
    def __init__(self, n=150, seed=1, col='#a9c4c8', a=.20, slant=.10):
        r = np.random.default_rng(seed); self.d = [(r.uniform(-60, W+60), r.uniform(0, H), r.uniform(.5, 1)) for _ in range(n)]
        self.col, self.a, self.sl = col, a, slant
    def draw(self, c, t):
        c.set_line_cap(1)
        for x, y, z in self.d:
            L = 95 * z; yy = (y + t * 2300 * z) % (H + 300) - 150; xx = x - self.sl * yy
            c.set_line_width(1.2 + 1.6 * z); c.set_source_rgba(*rgb(self.col, self.a * z)); c.move_to(xx, yy); c.line_to(xx - self.sl * L, yy + L); c.stroke()

# ---------- rendering ----------
def encode(path, frames):
    tmp = path.replace('.mp4', '.part.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', tmp], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(cv2.cvtColor(f, cv2.COLOR_BGR2RGB).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(tmp, path)

# ---------- sound ----------
SR = 48000
class Mix:
    def __init__(self, dur): self.n = int(dur * SR); self.dry = np.zeros((self.n, 2)); self.wet = np.zeros((self.n, 2)); self.r = np.random.default_rng(3)
    def add(self, x, at, g=1, pan=0, wet=.3):
        i = int(at * SR); x = x[:max(0, self.n - i)]
        st = np.stack([x * math.cos((pan+1)*math.pi/4), x * math.sin((pan+1)*math.pi/4)], 1) * g
        self.dry[i:i+len(x)] += st * (1 - wet); self.wet[i:i+len(x)] += st * wet
    def noise(self, d, lo, hi):
        from scipy.signal import butter, sosfilt
        return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), self.r.normal(0, 1, int(d * SR)))
    def tone(self, f, d, partials=((1, 1),), decay=None, att=.005):
        t = np.arange(int(d * SR)) / SR; x = sum(a * np.sin(2*np.pi*f*m*t + self.r.uniform(0, 6)) * (np.exp(-t * (decay or 0) * m**.7)) for m, a in partials)
        return x * np.minimum(1, t / att) * np.minimum(1, (d - t) / .05)
    def bell(self, f, d=3.5): return self.tone(f, d, ((1, 1), (2.01, .35), (3.9, .22), (6.7, .08)), 1.5)
    def hit(self, d=3):
        t = np.arange(int(d * SR)) / SR
        return np.sin(2*np.pi*(38*t + 14*(1-np.exp(-t*9)))) * np.exp(-t*1.9) + .35 * self.noise(d, 60, 700) * np.exp(-t*7)
    def screech(self, d, f=1250):
        """bowed string cluster that swells"""
        t = np.arange(int(d * SR)) / SR; x = 0
        for k in (1, 1.06, 1.125, .5, .53):
            ph = 2*np.pi*np.cumsum(f*k*(1 + .006*np.sin(2*np.pi*(5+k)*t) + .02*t/d)) / SR
            x = x + sum(np.sin(ph*m)/m**1.3 for m in range(1, 6))
        return x / 6 * (t / d)**2.4
    def drone(self, d, f=41.2):
        t = np.arange(int(d * SR)) / SR
        x = sum(a*np.sin(2*np.pi*f*m*t + 1.5*np.sin(2*np.pi*r*t)) for m, a, r in ((1, 1, .07), (1.007, .8, .11), (2.0, .4, .05), (2.97, .16, .13), (4.24, .09, .09)))
        return x / 2.4
    def save(self, path, end_cut=None):
        from scipy.signal import fftconvolve
        t = np.arange(int(3.2 * SR)) / SR
        ir = np.stack([self.r.normal(0, 1, len(t)) * np.exp(-t * 2.1) for _ in range(2)], 1); ir = np.cumsum(ir, 0) * .02 + ir * .5; ir -= ir.mean(0); ir /= np.sqrt((ir**2).sum(0))
        x = self.dry + np.stack([fftconvolve(self.wet[:, k], ir[:, k])[:self.n] for k in (0, 1)], 1)
        if end_cut: i = int(end_cut * SR); f = int(.03 * SR); x[i:i+f] *= np.linspace(1, 0, f)[:, None]; x[i+f:] = 0
        x = np.tanh(x / np.percentile(np.abs(x), 99.7) * .9)
        from scipy.io import wavfile; wavfile.write(path, SR, (x * .85 * 32767).astype(np.int16))
