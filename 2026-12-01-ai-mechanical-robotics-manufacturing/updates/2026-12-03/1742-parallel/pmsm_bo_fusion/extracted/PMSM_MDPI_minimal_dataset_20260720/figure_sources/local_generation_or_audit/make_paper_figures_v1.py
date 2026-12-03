from pathlib import Path
from math import sin, cos, pi, atan2

from PIL import Image, ImageDraw, ImageFont


OUT_DIR = Path(__file__).resolve().parent / "paper_figures_v1"
OUT_DIR.mkdir(parents=True, exist_ok=True)

BLACK = (28, 28, 28)
AXIS = (45, 45, 45)
GRID = (225, 225, 225)
LIGHT = (248, 248, 248)
MID = (120, 120, 120)
BLUE = (44, 123, 182)
ORANGE = (214, 96, 77)
GREEN = (27, 158, 119)
PURPLE = (117, 112, 179)
DARK = (35, 35, 35)
GRAY = (110, 110, 110)
RED = (190, 65, 65)
TEAL = (70, 150, 155)


def font(size, bold=False):
    name = "arialbd.ttf" if bold else "arial.ttf"
    return ImageFont.truetype(f"C:/Windows/Fonts/{name}", size)


F_TITLE = font(38, True)
F_PANEL = font(30, True)
F_SUB = font(25, True)
F_LABEL = font(24)
F_SMALL = font(20)
F_TINY = font(17)


def text_wh(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def center_text(draw, xy, text, fnt, fill=BLACK):
    draw.text(xy, text, font=fnt, fill=fill, anchor="mm")


def wrap_text(draw, text, fnt, max_width):
    lines = []
    for raw in text.split("\n"):
        words = raw.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            test = cur + " " + word
            if text_wh(draw, test, fnt)[0] <= max_width:
                cur = test
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_box(draw, xy, title, body="", title_font=F_SUB, body_font=F_SMALL,
             fill=LIGHT, outline=BLACK, width=2, dashed=False):
    x0, y0, x1, y1 = xy
    if dashed:
        dashed_rect(draw, xy, outline, width=width, dash=16)
    else:
        draw.rectangle(xy, fill=fill, outline=outline, width=width)
    cy = y0 + 24
    if title:
        center_text(draw, ((x0 + x1) / 2, cy), title, title_font)
        cy += 34
    if body:
        lines = wrap_text(draw, body, body_font, x1 - x0 - 34)
        for line in lines:
            center_text(draw, ((x0 + x1) / 2, cy), line, body_font, fill=BLACK)
            cy += body_font.size + 7


def dashed_line(draw, p0, p1, fill=BLACK, width=2, dash=12, gap=8):
    x0, y0 = p0
    x1, y1 = p1
    dx = x1 - x0
    dy = y1 - y0
    length = (dx * dx + dy * dy) ** 0.5
    if length == 0:
        return
    ux, uy = dx / length, dy / length
    dist = 0
    while dist < length:
        end = min(dist + dash, length)
        draw.line((x0 + ux * dist, y0 + uy * dist, x0 + ux * end, y0 + uy * end),
                  fill=fill, width=width)
        dist += dash + gap


def dashed_rect(draw, xy, fill=BLACK, width=2, dash=12):
    x0, y0, x1, y1 = xy
    dashed_line(draw, (x0, y0), (x1, y0), fill, width, dash)
    dashed_line(draw, (x1, y0), (x1, y1), fill, width, dash)
    dashed_line(draw, (x1, y1), (x0, y1), fill, width, dash)
    dashed_line(draw, (x0, y1), (x0, y0), fill, width, dash)


def arrow(draw, p0, p1, fill=BLACK, width=3, head=18):
    draw.line((p0[0], p0[1], p1[0], p1[1]), fill=fill, width=width)
    ang = atan2(p1[1] - p0[1], p1[0] - p0[0])
    pts = [
        p1,
        (p1[0] - head * cos(ang - pi / 6), p1[1] - head * sin(ang - pi / 6)),
        (p1[0] - head * cos(ang + pi / 6), p1[1] - head * sin(ang + pi / 6)),
    ]
    draw.polygon(pts, fill=fill)


def marker(draw, x, y, kind, color, size=9):
    if kind == "o":
        draw.ellipse((x - size, y - size, x + size, y + size), fill=color, outline=color)
    elif kind == "s":
        draw.rectangle((x - size, y - size, x + size, y + size), fill=color, outline=color)
    elif kind == "D":
        draw.polygon([(x, y - size), (x + size, y), (x, y + size), (x - size, y)],
                     fill=color, outline=color)
    elif kind == "^":
        draw.polygon([(x, y - size), (x + size, y + size), (x - size, y + size)],
                     fill=color, outline=color)
    elif kind == "v":
        draw.polygon([(x, y + size), (x + size, y - size), (x - size, y - size)],
                     fill=color, outline=color)


def fmt_tick(v):
    if abs(v) >= 10:
        return f"{v:.0f}"
    if abs(v) >= 1:
        return f"{v:.1f}"
    if abs(v) < 0.2 and abs(v) > 1e-12:
        return f"{v:.3f}"
    return f"{v:.2f}"


def draw_legend(draw, x, y, items, max_width=700):
    cur_x, cur_y = x, y
    for item in items:
        label = item["label"]
        color = item.get("color", BLACK)
        mk = item.get("marker", "o")
        dashed = item.get("dashed", False)
        sw = 58
        if cur_x + sw + text_wh(draw, label, F_TINY)[0] + 30 > x + max_width:
            cur_x = x
            cur_y += 30
        if dashed:
            dashed_line(draw, (cur_x, cur_y + 10), (cur_x + sw, cur_y + 10), color, 3, 10, 7)
        else:
            draw.line((cur_x, cur_y + 10, cur_x + sw, cur_y + 10), fill=color, width=4)
        marker(draw, cur_x + sw / 2, cur_y + 10, mk, color, 6)
        draw.text((cur_x + sw + 8, cur_y), label, font=F_TINY, fill=BLACK)
        cur_x += sw + text_wh(draw, label, F_TINY)[0] + 35


def line_chart(draw, bbox, xlabels, series, title, y_label, x_label="Offset bucket",
               y_min=0.0, y_max=None, panel=None, y_ticks=None, legend_width=820):
    x0, y0, x1, y1 = bbox
    if panel:
        draw.text((x0, y0), panel, font=F_PANEL, fill=BLACK)
    draw.text((x0 + 46, y0 + 5), title, font=F_SUB, fill=BLACK)
    left, top, right, bottom = 95, 120, 30, 75
    px0, py0, px1, py1 = x0 + left, y0 + top, x1 - right, y1 - bottom
    if y_max is None:
        y_max = max(max(s["values"]) for s in series) * 1.12
    if y_ticks is None:
        y_ticks = [y_min + (y_max - y_min) * i / 4 for i in range(5)]
    draw.rectangle((px0, py0, px1, py1), outline=AXIS, width=2)
    for t in y_ticks:
        yy = py1 - (t - y_min) / (y_max - y_min) * (py1 - py0)
        draw.line((px0, yy, px1, yy), fill=GRID, width=1)
        label = fmt_tick(t)
        tw, th = text_wh(draw, label, F_TINY)
        draw.text((px0 - tw - 10, yy - th / 2), label, font=F_TINY, fill=BLACK)
    n = len(xlabels)
    xs = [px0 + (px1 - px0) * i / (n - 1) for i in range(n)]
    for xi, lab in zip(xs, xlabels):
        draw.line((xi, py1, xi, py1 + 7), fill=AXIS, width=2)
        tw, th = text_wh(draw, lab, F_TINY)
        draw.text((xi - tw / 2, py1 + 12), lab, font=F_TINY, fill=BLACK)
    draw.text((px0, py0 - 32), y_label, font=F_TINY, fill=BLACK)
    center_text(draw, ((px0 + px1) / 2, y1 - 22), x_label, F_TINY, fill=BLACK)
    draw_legend(draw, px0 + 8, y0 + 42, series, max_width=legend_width)
    for s in series:
        vals = s["values"]
        pts = []
        for xi, v in zip(xs, vals):
            yy = py1 - (v - y_min) / (y_max - y_min) * (py1 - py0)
            pts.append((xi, yy))
        for a, b in zip(pts[:-1], pts[1:]):
            if s.get("dashed"):
                dashed_line(draw, a, b, s["color"], 4, 12, 8)
            else:
                draw.line((a[0], a[1], b[0], b[1]), fill=s["color"], width=4)
        for xi, yy in pts:
            marker(draw, xi, yy, s.get("marker", "o"), s["color"], 8)


def grouped_bar(draw, bbox, categories, series, title, y_label, y_min=0.0,
                y_max=None, panel=None, y_ticks=None, legend_width=700):
    x0, y0, x1, y1 = bbox
    if panel:
        draw.text((x0, y0), panel, font=F_PANEL, fill=BLACK)
    draw.text((x0 + 46, y0 + 5), title, font=F_SUB, fill=BLACK)
    left, top, right, bottom = 95, 120, 30, 90
    px0, py0, px1, py1 = x0 + left, y0 + top, x1 - right, y1 - bottom
    if y_max is None:
        y_max = max(max(s["values"]) for s in series) * 1.18
    if y_ticks is None:
        y_ticks = [y_min + (y_max - y_min) * i / 4 for i in range(5)]
    draw.rectangle((px0, py0, px1, py1), outline=AXIS, width=2)
    for t in y_ticks:
        yy = py1 - (t - y_min) / (y_max - y_min) * (py1 - py0)
        draw.line((px0, yy, px1, yy), fill=GRID, width=1)
        label = fmt_tick(t)
        tw, th = text_wh(draw, label, F_TINY)
        draw.text((px0 - tw - 10, yy - th / 2), label, font=F_TINY, fill=BLACK)
    draw.text((px0, py0 - 32), y_label, font=F_TINY, fill=BLACK)
    draw_legend(draw, px0 + 8, y0 + 42, series, max_width=legend_width)
    n_cat = len(categories)
    n_ser = len(series)
    group_w = (px1 - px0) / n_cat
    bar_w = group_w * 0.68 / n_ser
    for i, cat in enumerate(categories):
        cx = px0 + group_w * (i + 0.5)
        start = cx - bar_w * n_ser / 2
        for j, s in enumerate(series):
            v = s["values"][i]
            yy = py1 - (v - y_min) / (y_max - y_min) * (py1 - py0)
            bx0 = start + j * bar_w + bar_w * 0.08
            bx1 = start + (j + 1) * bar_w - bar_w * 0.08
            draw.rectangle((bx0, yy, bx1, py1), fill=s["color"], outline=s["color"])
        tw, th = text_wh(draw, cat, F_TINY)
        draw.text((cx - tw / 2, py1 + 14), cat, font=F_TINY, fill=BLACK)


def compact_line_chart(draw, bbox, xlabels, series, title, y_label, y_min, y_max,
                       y_ticks, panel):
    x0, y0, x1, y1 = bbox
    draw.text((x0, y0), panel, font=F_PANEL, fill=BLACK)
    draw.text((x0 + 42, y0 + 2), title, font=F_SUB, fill=BLACK)
    left, top, right, bottom = 72, 138, 24, 64
    px0, py0, px1, py1 = x0 + left, y0 + top, x1 - right, y1 - bottom
    draw.rectangle((px0, py0, px1, py1), outline=AXIS, width=2)
    draw.text((px0, py0 - 34), y_label, font=F_TINY, fill=BLACK)
    draw_legend(draw, px0 + 8, y0 + 48, series, max_width=(px1 - px0 - 8))
    for t in y_ticks:
        yy = py1 - (t - y_min) / (y_max - y_min) * (py1 - py0)
        draw.line((px0, yy, px1, yy), fill=GRID, width=1)
        if abs(t) < 1e-12:
            label = "0"
        elif abs(t) < 0.1:
            label = f"{t:.3f}"
        else:
            label = fmt_tick(t)
        tw, th = text_wh(draw, label, F_TINY)
        draw.text((px0 - tw - 10, yy - th / 2), label, font=F_TINY, fill=BLACK)
    n = len(xlabels)
    xs = [px0 + (px1 - px0) * i / (n - 1) for i in range(n)]
    for xi, lab in zip(xs, xlabels):
        draw.line((xi, py1, xi, py1 + 7), fill=AXIS, width=2)
        tw, th = text_wh(draw, lab, F_TINY)
        draw.text((xi - tw / 2, py1 + 12), lab, font=F_TINY, fill=BLACK)
    center_text(draw, ((px0 + px1) / 2, y1 - 18), "Offset bucket", F_TINY, fill=BLACK)
    for s in series:
        pts = []
        for xi, v in zip(xs, s["values"]):
            yy = py1 - (v - y_min) / (y_max - y_min) * (py1 - py0)
            pts.append((xi, yy))
        for a, b in zip(pts[:-1], pts[1:]):
            if s.get("dashed"):
                dashed_line(draw, a, b, s["color"], 4, 12, 8)
            else:
                draw.line((a[0], a[1], b[0], b[1]), fill=s["color"], width=4)
        for xi, yy in pts:
            marker(draw, xi, yy, s.get("marker", "o"), s["color"], 8)


def save(img, name):
    path = OUT_DIR / name
    img.save(path, "PNG", dpi=(300, 300))
    return path


def make_fig2():
    img = Image.new("RGB", (1800, 1120), "white")
    d = ImageDraw.Draw(img)
    center_text(d, (900, 58), "Simulation Topology and Paired Data-Generation Protocol", F_TITLE)
    d.line((110, 105, 1690, 105), fill=BLACK, width=2)

    # Source and drive.
    d.ellipse((95, 215, 205, 325), outline=BLACK, width=3)
    for i in range(45):
        x = 118 + i * 1.45
        y = 270 + 15 * sin(i / 44 * 2 * pi)
        if i:
            d.line((px, py, x, y), fill=BLACK, width=2)
        px, py = x, y
    center_text(d, (150, 353), "DC link", F_SMALL)
    d.line((205, 270, 270, 270), fill=BLACK, width=3)
    d.line((245, 232, 245, 308), fill=BLACK, width=2)
    d.line((260, 232, 260, 308), fill=BLACK, width=2)

    draw_box(d, (295, 205, 475, 335), "PWM inverter", "abc to dq voltage\ncommands", fill=(252, 252, 252))
    for yy in (235, 270, 305):
        d.line((475, yy, 565, yy), fill=BLACK, width=2)
    d.ellipse((565, 200, 805, 340), outline=BLACK, width=3)
    center_text(d, (685, 248), "PMSM", F_SUB)
    center_text(d, (685, 284), "d-q plant", F_SMALL)
    d.line((805, 270, 920, 270), fill=BLACK, width=3)
    draw_box(d, (920, 205, 1140, 335), "Sampling", "10 kHz window\nu_d,u_q,i_d,i_q,w_e", fill=(252, 252, 252))
    arrow(d, (1140, 270), (1260, 270))
    draw_box(d, (1260, 165, 1635, 375), "Paired tensors",
             "X_ref: healthy reference\nX_diag: same motor, faulted\ny=[eps_R, eps_psi]",
             fill=(252, 252, 252))

    # Inputs underneath.
    draw_box(d, (250, 475, 555, 650), "Operating profiles",
             "speed step/ramp\nload step/ramp\nvoltage step + jitter")
    draw_box(d, (630, 475, 965, 650), "Motor population",
             "R_s,L_d,L_q,psi_f sampled\nwithin ID/mid/far/xtm/ext\n(10/20/30/40/50 percent)")
    draw_box(d, (1035, 475, 1365, 650), "Fault injection",
             "eps_R increases R_s\neps_psi reduces psi_f\nquasi-static per window")
    for p0, p1 in [((400, 475), (390, 335)), ((800, 475), (705, 340)), ((1200, 475), (1410, 375))]:
        arrow(d, p0, p1, fill=GRAY, width=2, head=14)

    # Realism bundle and limitation boundary.
    draw_box(d, (145, 735, 820, 1010), "Non-saturation realism bundle",
             "noise + ADC quantization + harmonics (5/7/11/13)\n"
             "cross-coupling + iron loss; no magnetic saturation",
             fill=(250, 250, 250))
    draw_box(d, (945, 735, 1645, 1010), "Model-boundary case",
             "magnetic saturation is treated as a limitation case because it violates\n"
             "the constant-parameter d-q observer assumption",
             fill="white", outline=RED, dashed=True)

    # Small waveform insets.
    def mini_wave(x, y, color, clipped=False, noisy=False):
        d.rectangle((x, y, x + 210, y + 92), outline=MID, width=1)
        pts = []
        for i in range(120):
            xx = x + 12 + i * 1.55
            val = 30 * sin(i / 119 * 2.3 * pi)
            if clipped:
                val = max(min(val, 18), -18)
            if noisy:
                val += 4 * sin(i * 1.7)
            yy = y + 46 - val
            pts.append((xx, yy))
        for a, b in zip(pts[:-1], pts[1:]):
            d.line((a[0], a[1], b[0], b[1]), fill=color, width=2)
    mini_wave(210, 890, BLUE, noisy=False)
    mini_wave(455, 890, GREEN, noisy=True)
    mini_wave(1020, 890, RED, clipped=True)
    center_text(d, (315, 1000), "ideal", F_TINY)
    center_text(d, (560, 1000), "realistic", F_TINY)
    center_text(d, (1125, 1000), "saturation boundary", F_TINY, fill=RED)

    # Flow arrows.
    arrow(d, (270, 270), (295, 270))
    arrow(d, (475, 270), (565, 270))
    arrow(d, (805, 270), (920, 270))
    d.text((1260, 405), "Same motor sample is shared by X_ref and X_diag.",
           font=F_SMALL, fill=BLACK)
    return save(img, "fig2_simulation_topology.png")


def make_fig3():
    img = Image.new("RGB", (2700, 780), "white")
    d = ImageDraw.Draw(img)
    center_text(d, (1350, 58), "OOD Performance and Far-Bucket Channel Decomposition", F_TITLE)
    d.line((110, 105, 2590, 105), fill=BLACK, width=2)
    x = ["ID\n10%", "mid\n20%", "far\n30%", "xtm\n40%", "ext\n50%"]
    line_chart(
        d, (60, 145, 910, 710), x,
        [
            {"label": "Deployable fusion", "values": [0.0210, 0.0334, 0.0500, 0.0612, 0.0799], "color": BLUE, "marker": "o"},
            {"label": "Physics v15", "values": [0.0245, 0.0387, 0.0562, 0.0690, 0.0889], "color": ORANGE, "marker": "D"},
            {"label": "AttnLSTM", "values": [0.0243, 0.0375, 0.0569, 0.0710, 0.0914], "color": GREEN, "marker": "^", "dashed": True},
            {"label": "SASEN", "values": [0.0211, 0.0305, 0.0470, 0.0614, 0.0804], "color": PURPLE, "marker": "s"},
            {"label": "Demag-PINN", "values": [0.0332, 0.0505, 0.0709, 0.0904, 0.1062], "color": GRAY, "marker": "v", "dashed": True},
        ],
        "A  Five-bucket total MAE", "MAE", y_min=0.020, y_max=0.112,
        y_ticks=[0.020, 0.040, 0.060, 0.080, 0.100, 0.112], legend_width=700
    )
    grouped_bar(
        d, (980, 145, 1790, 710),
        ["v15", "Attn", "Fusion", "SASEN", "Demag"],
        [
            {"label": "eps_R channel", "values": [0.0971, 0.0877, 0.0842, 0.0707, 0.1110], "color": ORANGE},
        ],
        "B  Far-bucket resistance channel", "eps_R MAE", y_min=0.065, y_max=0.115,
        y_ticks=[0.065, 0.080, 0.095, 0.110, 0.115], legend_width=620
    )
    grouped_bar(
        d, (1860, 145, 2640, 710),
        ["v15", "Attn", "Fusion", "SASEN", "Demag"],
        [
            {"label": "eps_psi channel", "values": [0.0153, 0.0261, 0.0158, 0.0233, 0.0307], "color": BLUE},
        ],
        "C  Far-bucket flux channel", "eps_psi MAE", y_min=0.014, y_max=0.032,
        y_ticks=[0.014, 0.018, 0.022, 0.026, 0.030, 0.032], legend_width=620
    )
    return save(img, "fig3_ood_total_and_far_channels.png")


def make_fig4():
    img = Image.new("RGB", (3600, 850), "white")
    d = ImageDraw.Draw(img)
    center_text(d, (1800, 58), "Why Channel-Wise Fusion Is Necessary", F_TITLE)
    d.line((110, 105, 3490, 105), fill=BLACK, width=2)
    x3 = ["ID", "mid", "far"]
    compact_line_chart(
        d, (70, 150, 905, 735), x3,
        [
            {"label": "Attn only", "values": [0.0243, 0.0375, 0.0569], "color": BLUE, "marker": "o", "dashed": True},
            {"label": "Physics v15", "values": [0.0245, 0.0387, 0.0562], "color": ORANGE, "marker": "D", "dashed": True},
            {"label": "Global alpha", "values": [0.0224, 0.0348, 0.0513], "color": GRAY, "marker": "s"},
            {"label": "Channel-wise", "values": [0.0210, 0.0334, 0.0500], "color": GREEN, "marker": "^"},
        ],
        "Total MAE in fusion ablation", "MAE", 0.020, 0.058,
        [0.020, 0.030, 0.040, 0.050, 0.058], "A"
    )
    compact_line_chart(
        d, (950, 150, 1785, 735), x3,
        [
            {"label": "BO alpha_R", "values": [0.393, 0.393, 0.393], "color": ORANGE, "marker": "D"},
            {"label": "BO alpha_psi", "values": [0.836, 0.836, 0.836], "color": BLUE, "marker": "o"},
            {"label": "Global alpha", "values": [0.57, 0.57, 0.57], "color": GRAY, "marker": "s", "dashed": True},
        ],
        "BO trust weights used for fusion", "alpha", 0, 1.05,
        [0, 0.25, 0.50, 0.75, 1.00], "B"
    )
    compact_line_chart(
        d, (1830, 150, 2665, 735), x3,
        [
            {"label": "R: Attn", "values": [0.0366, 0.0573, 0.0877], "color": BLUE, "marker": "o"},
            {"label": "R: Physics v15", "values": [0.0421, 0.0662, 0.0971], "color": ORANGE, "marker": "D"},
            {"label": "R: Channel-wise", "values": [0.0349, 0.0555, 0.0842], "color": GREEN, "marker": "^", "dashed": True},
        ],
        "R channel: data-dominant selection", "R-channel MAE", 0.030, 0.105,
        [0.030, 0.055, 0.080, 0.105], "C"
    )
    compact_line_chart(
        d, (2710, 150, 3545, 735), x3,
        [
            {"label": "psi: Attn", "values": [0.0120, 0.0178, 0.0261], "color": BLUE, "marker": "o"},
            {"label": "psi: Physics v15", "values": [0.0070, 0.0113, 0.0153], "color": ORANGE, "marker": "D"},
            {"label": "psi: Channel-wise", "values": [0.0070, 0.0113, 0.0158], "color": GREEN, "marker": "^", "dashed": True},
        ],
        "psi channel: physics-dominant selection", "psi-channel MAE", 0.005, 0.027,
        [0.005, 0.010, 0.015, 0.020, 0.025], "D"
    )
    d.text((110, 800), "Ablation data: official v15/Attn BO fusion on ID/mid/far domains; xtm/ext channel splits were not exported in this run.",
           font=F_TINY, fill=GRAY)
    return save(img, "fig4_channelwise_fusion_mechanism.png")


def make_fig5():
    img = Image.new("RGB", (1800, 1120), "white")
    d = ImageDraw.Draw(img)
    center_text(d, (900, 58), "Identifiability Evidence Behind the Channel Split", F_TITLE)
    d.line((110, 105, 1690, 105), fill=BLACK, width=2)
    grouped_bar(
        d, (75, 145, 785, 535),
        ["ID", "far", "ext"],
        [
            {"label": "sin(theta_R)", "values": [0.021, 0.026, 0.039], "color": ORANGE},
            {"label": "kappa / 1e6", "values": [0.014, 0.012, 0.010], "color": GRAY},
        ],
        "A  R column is nearly degenerate with inductance", "diagnostic value",
        y_min=0, y_max=0.045, y_ticks=[0, 0.01, 0.02, 0.03, 0.04], legend_width=560
    )
    grouped_bar(
        d, (75, 625, 785, 1050),
        ["ID", "far", "ext"],
        [
            {"label": "CRLB std floor", "values": [0.099, 0.083, 0.069], "color": BLUE},
            {"label": "observed std approx.", "values": [0.197, 0.219, 0.270], "color": GRAY},
        ],
        "B  CRLB floor for unbiased R estimation", "std of eps_R",
        y_min=0, y_max=0.30, y_ticks=[0, 0.075, 0.15, 0.225, 0.30], legend_width=560
    )

    def draw_dual_axis_panel(bbox):
        x0, y0, x1, y1 = bbox
        d.text((x0, y0), "C", font=F_PANEL, fill=BLACK)
        d.text((x0 + 46, y0 + 5), "Offset-resolved R collapse and axis split", font=F_SUB, fill=BLACK)

        bins = ["0-5", "5-10", "10-15", "15-20", "20-25", "25-30%"]
        r_mae = [0.0249, 0.0445, 0.0591, 0.0753, 0.0747, 0.1171]
        p_mae = [0.0037, 0.0065, 0.0102, 0.0121, 0.0121, 0.0179]
        r_phys_cos = [0.946, 0.981, 0.955, 0.720, 0.848, 0.367]
        # The remaining gradient-cosine diagnostics are available for aggregate ID/mid/far buckets.
        r_data_cos = [0.93, 0.89, 0.93]
        psi_phys_cos = [0.844, 0.797, 0.655]
        psi_data_cos = [0.468, 0.620, 0.504]
        legend = [
            {"label": "eps_R MAE", "color": ORANGE, "marker": "D"},
            {"label": "eps_psi MAE", "color": BLUE, "marker": "o"},
            {"label": "R phys. cos", "color": PURPLE, "marker": "^"},
            {"label": "R data cos", "color": PURPLE, "marker": "v", "dashed": True},
            {"label": "psi phys. cos", "color": TEAL, "marker": "s"},
            {"label": "psi data cos", "color": TEAL, "marker": "D", "dashed": True},
        ]
        draw_legend(d, x0 + 98, y0 + 48, legend, max_width=x1 - x0 - 135)

        px0, py0, px1, py1 = x0 + 95, y0 + 145, x1 - 105, y0 + 575
        d.rectangle((px0, py0, px1, py1), outline=AXIS, width=2)
        left_min, left_max = 0.0, 0.125
        right_min, right_max = 0.0, 1.0
        for t in [0, 0.03, 0.06, 0.09, 0.12]:
            yy = py1 - (t - left_min) / (left_max - left_min) * (py1 - py0)
            d.line((px0, yy, px1, yy), fill=GRID, width=1)
            lab = "0" if t == 0 else f"{t:.2f}"
            tw, th = text_wh(d, lab, F_TINY)
            d.text((px0 - tw - 10, yy - th / 2), lab, font=F_TINY, fill=BLACK)
        for t in [0, 0.25, 0.50, 0.75, 1.00]:
            yy = py1 - (t - right_min) / (right_max - right_min) * (py1 - py0)
            lab = f"{t:.2f}" if t < 1 else "1.00"
            tw, th = text_wh(d, lab, F_TINY)
            d.text((px1 + 10, yy - th / 2), lab, font=F_TINY, fill=PURPLE)
        d.text((px0, py0 - 34), "MAE", font=F_TINY, fill=BLACK)
        rt = "gradient cosine"
        tw, _ = text_wh(d, rt, F_TINY)
        d.text((px1 - tw, py0 - 34), rt, font=F_TINY, fill=PURPLE)

        xs = [px0 + (px1 - px0) * i / (len(bins) - 1) for i in range(len(bins))]
        for xi, lab in zip(xs, bins):
            d.line((xi, py1, xi, py1 + 7), fill=AXIS, width=2)
            tw, th = text_wh(d, lab, F_TINY)
            d.text((xi - tw / 2, py1 + 12), lab, font=F_TINY, fill=BLACK)
        center_text(d, ((px0 + px1) / 2, py1 + 56), "max parameter offset bucket", F_TINY)

        boundary_x = (xs[4] + xs[5]) / 2
        dashed_line(d, (boundary_x, py0), (boundary_x, py1), RED, width=2, dash=10, gap=8)
        d.text((boundary_x - 128, py0 + 8), "20-30% R-physics drop", font=F_TINY, fill=RED)

        def y_left(v):
            return py1 - (v - left_min) / (left_max - left_min) * (py1 - py0)

        def y_right(v):
            return py1 - (v - right_min) / (right_max - right_min) * (py1 - py0)

        def plot(vals, color, mk, dashed=False, right=False, xcoords=None):
            xcoords = xcoords if xcoords is not None else xs
            pts = [(xi, y_right(v) if right else y_left(v)) for xi, v in zip(xcoords, vals)]
            for a, b in zip(pts[:-1], pts[1:]):
                if dashed:
                    dashed_line(d, a, b, color, width=4, dash=12, gap=8)
                else:
                    d.line((a[0], a[1], b[0], b[1]), fill=color, width=4)
            for xi, yy in pts:
                marker(d, xi, yy, mk, color, 8)

        plot(r_mae, ORANGE, "D")
        plot(p_mae, BLUE, "o")
        aggregate_xs = [xs[1], xs[3], xs[5] - 18]
        plot(r_phys_cos, PURPLE, "^", right=True)
        plot(r_data_cos, PURPLE, "v", dashed=True, right=True, xcoords=aggregate_xs)
        plot(psi_phys_cos, TEAL, "s", right=True, xcoords=aggregate_xs)
        plot(psi_data_cos, TEAL, "D", dashed=True, right=True, xcoords=aggregate_xs)

        # Small axis-split inset: q-axis contamination explains why joint R physics is weaker.
        ix0, iy0, ix1, iy1 = x0 + 95, y0 + 675, x1 - 35, y1 - 35
        d.text((ix0, iy0), "R-gradient cosine by residual axis", font=F_SMALL, fill=BLACK)
        small_legend = [
            {"label": "q-axis only", "color": GRAY, "marker": "s"},
            {"label": "d-axis only", "color": GREEN, "marker": "^"},
            {"label": "joint d+q", "color": DARK, "marker": "D"},
        ]
        draw_legend(d, ix0, iy0 + 34, small_legend, max_width=ix1 - ix0 - 20)
        bx0, by0, bx1, by1 = ix0 + 68, iy0 + 98, ix1 - 20, iy1 - 45
        d.rectangle((bx0, by0, bx1, by1), outline=AXIS, width=2)
        for t in [0, 0.25, 0.50, 0.75, 1.00]:
            yy = by1 - t * (by1 - by0)
            d.line((bx0, yy, bx1, yy), fill=GRID, width=1)
            lab = "0" if t == 0 else f"{t:.2f}"
            tw, th = text_wh(d, lab, F_TINY)
            d.text((bx0 - tw - 8, yy - th / 2), lab, font=F_TINY, fill=BLACK)
        cats = ["ID", "mid", "far"]
        vals = [
            ("q-axis only", [0.165, 0.152, 0.103], GRAY),
            ("d-axis only", [0.974, 0.979, 0.437], GREEN),
            ("joint d+q", [0.575, 0.546, 0.268], DARK),
        ]
        group_w = (bx1 - bx0) / len(cats)
        bar_w = group_w * 0.20
        for i, cat in enumerate(cats):
            cx = bx0 + group_w * (i + 0.5)
            for j, (_, arr, color) in enumerate(vals):
                v = arr[i]
                yy = by1 - v * (by1 - by0)
                bx = cx + (j - 1) * bar_w * 1.25
                d.rectangle((bx - bar_w / 2, yy, bx + bar_w / 2, by1), fill=color, outline=color)
            tw, th = text_wh(d, cat, F_TINY)
            d.text((cx - tw / 2, by1 + 12), cat, font=F_TINY, fill=BLACK)

    draw_dual_axis_panel((835, 145, 1725, 1050))

    d.text((113, 1080), "Condition numbers are scaled by 1e6; R-physics cosine uses fine offset bins; other cosine markers use aggregate ID/mid/far diagnostics.",
           font=F_TINY, fill=GRAY)
    return save(img, "fig5_identifiability_diagnostics.png")


def make_fig6():
    img = Image.new("RGB", (2700, 780), "white")
    d = ImageDraw.Draw(img)
    center_text(d, (1350, 58), "SASEN Complementarity and Upper-Bound Fusion", F_TITLE)
    d.line((110, 105, 2590, 105), fill=BLACK, width=2)
    x = ["ID\n10%", "mid\n20%", "far\n30%", "xtm\n40%", "ext\n50%"]
    line_chart(
        d, (60, 145, 890, 710), x,
        [
            {"label": "v15", "values": [0.02455, 0.03874, 0.05619, 0.06902, 0.08895], "color": ORANGE, "marker": "D"},
            {"label": "SASEN", "values": [0.02112, 0.03045, 0.04703, 0.06135, 0.08037], "color": PURPLE, "marker": "s"},
            {"label": "v15+Attn", "values": [0.02100, 0.03340, 0.05000, 0.06120, 0.07990], "color": BLUE, "marker": "o"},
            {"label": "v15+SASEN", "values": [0.01824, 0.02791, 0.04368, 0.05474, 0.07339], "color": DARK, "marker": "^"},
        ],
        "A  Total MAE across offset buckets", "MAE",
        y_min=0.018, y_max=0.092, y_ticks=[0.02, 0.04, 0.06, 0.08, 0.09],
        legend_width=660
    )
    grouped_bar(
        d, (955, 145, 1760, 710),
        ["v15", "Attn", "SASEN", "v15+\nSASEN"],
        [
            {"label": "eps_R far", "values": [0.09709, 0.08770, 0.07073, 0.07190], "color": ORANGE},
        ],
        "B  Far-bucket resistance channel", "eps_R MAE",
        y_min=0.060, y_max=0.105, y_ticks=[0.060, 0.075, 0.090, 0.105],
        legend_width=520
    )
    grouped_bar(
        d, (1825, 145, 2630, 710),
        ["v15", "Attn", "SASEN", "v15+\nSASEN"],
        [
            {"label": "eps_psi far", "values": [0.01528, 0.02610, 0.02333, 0.01546], "color": BLUE},
        ],
        "C  Far-bucket flux channel", "eps_psi MAE",
        y_min=0.014, y_max=0.028, y_ticks=[0.014, 0.018, 0.022, 0.026, 0.028],
        legend_width=520
    )
    return save(img, "fig6_sasen_complementarity.png")


def make_contact(paths):
    thumbs = []
    for p in paths:
        im = Image.open(p).convert("RGB")
        im.thumbnail((820, 510))
        thumbs.append((p, im.copy()))
    W, H = 1800, 1900
    sheet = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(sheet)
    center_text(d, (900, 46), "Remaining Paper Figures - Draft v1 Contact Sheet", F_TITLE)
    positions = [(80, 105), (900, 105), (80, 700), (900, 700), (490, 1295)]
    for (p, im), (x, y) in zip(thumbs, positions):
        d.rectangle((x - 10, y - 10, x + im.width + 10, y + im.height + 44),
                    outline=(210, 210, 210), width=2)
        sheet.paste(im, (x, y))
        d.text((x, y + im.height + 12), p.name, font=F_SMALL, fill=BLACK)
    path = OUT_DIR / "all_remaining_figures_contact_sheet.png"
    sheet.save(path, "PNG", dpi=(200, 200))
    return path


def main():
    paths = [
        make_fig2(),
        make_fig3(),
        make_fig4(),
        make_fig5(),
        make_fig6(),
    ]
    contact = make_contact(paths)
    print("Generated:")
    for p in paths + [contact]:
        print(p)


if __name__ == "__main__":
    main()
