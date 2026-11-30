#!/usr/bin/env python3
"""Spinning 3D ASCII apple for the terminal. Ctrl+C to quit."""
import math, os, sys, time, shutil

SHADES = ".,-~:;=!*#$@"

def apple_surface():
    """Sample points + normals of an apple (surface of revolution), stem, and leaf."""
    pts = []
    # Apple body: profile r(t), z(t) for t in [0, pi] (top -> bottom), with dimples.
    def profile(t):
        s = math.sin(t)
        r = s * (1.0 + 0.12 * math.cos(t)) * (1 - 0.1 * math.exp(-((t - 0.15) / 0.25) ** 2))
        z = math.cos(t) * (0.95 - 0.15 * math.cos(t))
        # dimple at top and bottom
        z -= 0.25 * math.exp(-(t / 0.35) ** 2)
        z += 0.12 * math.exp(-((math.pi - t) / 0.35) ** 2)
        return r, z
    NT, NU = 160, 400
    for i in range(1, NT):
        t = math.pi * i / NT
        r, z = profile(t)
        r1, z1 = profile(t + 1e-4)
        dr, dz = (r1 - r) / 1e-4, (z1 - z) / 1e-4
        for j in range(NU):
            u = 2 * math.pi * j / NU
            cu, su = math.cos(u), math.sin(u)
            # normal of surface of revolution: (dz*cos, dz*sin, -dr), outward
            nx, ny, nz = dz * cu, dz * su, -dr
            n = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
            nx, ny, nz = -nx / n, -ny / n, -nz / n
            pts.append((r * cu, r * su, z, nx, ny, nz, 0))
    # Stem: thin curved cylinder rising from the top dimple
    for i in range(40):
        h = i / 39
        cx, cz = 0.12 * h * h, 0.55 + 0.45 * h
        for j in range(24):
            u = 2 * math.pi * j / 24
            cu, su = math.cos(u), math.sin(u)
            pts.append((cx + 0.05 * cu, 0.05 * su, cz, cu, su, 0.0, 1))
    # Leaf: flat curved blade off the stem
    for i in range(120):
        a = i / 119
        w = 0.2 * math.sin(math.pi * a) ** 0.8
        for j in range(-30, 31):
            b = j / 30 * w
            x = -0.03 - 0.6 * a
            y = b
            z = 0.9 + 0.35 * a - 0.15 * a * a + 0.6 * b * b
            pts.append((x, y, z, 0.35, -1.2 * b, 1.0, 2))
    return pts

COLORS = {
    0: [52, 88, 124, 160, 196, 203, 210, 217],  # red body, dark -> light
    1: [52, 58, 94, 130, 136, 137, 173, 180],   # brown stem
    2: [22, 28, 34, 40, 70, 76, 113, 150],      # green leaf
}

def render(pts, A, B, W, H, color):
    cA, sA, cB, sB = math.cos(A), math.sin(A), math.cos(B), math.sin(B)
    zbuf = [[-1e9] * W for _ in range(H)]
    out = [[" "] * W for _ in range(H)]
    scale = min(W / 2.0, H) * 0.42
    lx, ly, lz = -0.5, 0.6, 0.62  # light direction (toward viewer, up-left)
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    for x, y, z, nx, ny, nz, part in pts:
        # spin around vertical (z) axis
        x1 = x * cA - y * sA; y1 = x * sA + y * cA
        n1x = nx * cA - ny * sA; n1y = nx * sA + ny * cA
        # tilt toward viewer around x axis
        y2 = y1 * cB - z * sB; z2 = y1 * sB + z * cB
        n2y = n1y * cB - nz * sB; n2z = n1y * sB + nz * cB
        # screen: x right, z up, y2 = depth (toward viewer)
        sx = int(W / 2 + x1 * scale * 2)
        sy = int(H / 2 - z2 * scale)
        if 0 <= sx < W and 0 <= sy < H and y2 > zbuf[sy][sx]:
            zbuf[sy][sx] = y2
            L = n1x * lx + n2z * ly + n2y * lz
            if part == 2:
                L = abs(L)  # two-sided leaf
            L = 0.12 + 0.88 * max(0.0, L)
            ch = SHADES[min(len(SHADES) - 1, int(L * (len(SHADES) - 1)))]
            if color:
                pal = COLORS[part]
                c = pal[min(len(pal) - 1, int(L * len(pal)))]
                ch = f"\x1b[38;5;{c}m{ch}"
            out[sy][sx] = ch
    reset = "\x1b[0m" if color else ""
    return "\n".join("".join(row) + reset for row in out)

def main():
    color = "--no-color" not in sys.argv and sys.stdout.isatty()
    once = "--once" in sys.argv
    pts = apple_surface()
    A, B = 0.0, 0.35
    if once:
        print(render(pts, 0.6, B, 80, 36, color))
        return
    sys.stdout.write("\x1b[?25l\x1b[2J")
    try:
        while True:
            cols, rows = shutil.get_terminal_size((80, 40))
            frame = render(pts, A, B, cols, rows - 1, color)
            sys.stdout.write("\x1b[H" + frame)
            sys.stdout.flush()
            A += 0.07
            time.sleep(0.03)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\x1b[2J\x1b[H")

if __name__ == "__main__":
    main()
