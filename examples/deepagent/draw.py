# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""Li et al., DeepAgent: A General Reasoning Agent with Scalable Toolsets, Figure 3
https://arxiv.org/pdf/2510.21618#page=3

Run uv run draw.py. Requires a Chromium browser. Coordinates are PDF points of the
paper page, so the viewBox starts at the figure's upper left (62.2, 78.8).
No paper, image or font file is read.
"""

import math
from html import escape
from pathlib import Path

X0, Y0, W, H = 62.2, 78.8, 485.3, 207.4
parts = []
FONT = "Times New Roman,Times,Liberation Serif,serif"
G = "404040"  # dark grey used for outlines, arrows and icons

# dash patterns (dash, gap, ...) in points
DD = (2.7, 2.05, 0.7, 2.05)  # dash-dot, thin
DF = (3.45, 2.55, 0.9, 2.55)  # dash-dot, frames
D1 = (2.05, 0.7)  # short dash
D2 = (2.6, 0.85)  # medium dash
DOT = (0.66, 0.66)


def add(s):
    parts.append(s)


def dash_attr(dash, first=None, start=None):
    if not dash:
        return ""
    off = 0.0
    if first is not None and start is not None:
        period = sum(dash)
        off = (-(first - start)) % period
    return (
        f' stroke-dasharray="{" ".join(str(v) for v in dash)}"'
        + (f' stroke-dashoffset="{off:.2f}"' if off else "")
    )


def rect(x0, y0, x1, y1, r=0, fill=None, stroke=None, lw=0.7, dash=None, first=None, op=None):
    """Rounded rectangle; (x0, y0, x1, y1) is the stroke centreline."""
    f = "none" if fill is None else "#" + fill
    s = f' stroke="#{stroke}" stroke-width="{lw}"' if stroke else ""
    d = dash_attr(dash, first, x0 + r) if stroke else ""
    o = f' fill-opacity="{op}"' if op is not None else ""
    add(
        f'<rect x="{x0}" y="{y0}" width="{x1 - x0:.2f}" height="{y1 - y0:.2f}" rx="{r}" '
        f'fill="{f}"{o}{s}{d}/>'
    )


def poly(d, fill=None, stroke=None, lw=0.7, dash=None, cap="butt"):
    f = "none" if fill is None else "#" + fill
    s = (
        f' stroke="#{stroke}" stroke-width="{lw}" stroke-linecap="{cap}" stroke-linejoin="round"'
        if stroke
        else ""
    )
    add(f'<path d="{d}" fill="{f}"{s}{dash_attr(dash)}/>')


def line(pts, color=G, lw=0.41, dash=None, cap="butt"):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts)
    poly(d, None, color, lw, dash, cap)


def circle(cx, cy, d, fill, lw=0.45, stroke="000000"):
    add(f'<circle cx="{cx}" cy="{cy}" r="{d / 2:.2f}" fill="#{fill}" stroke="#{stroke}" stroke-width="{lw}"/>')


def tri_arrow(x0, y0, x1, y1, color=G, dotted=False):
    """Straight arrow with a solid triangular head; (x1, y1) is the tip."""
    ang = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(ang), math.sin(ang)
    hx, hy = x1 - 2.74 * ux, y1 - 2.74 * uy
    line([(x0, y0), (hx + 0.1 * ux, hy + 0.1 * uy)], color, 0.86, DOT_ARROW if dotted else None)
    nx, ny = -uy * 1.37, ux * 1.37
    poly(f"M{hx + nx:.2f},{hy + ny:.2f} L{x1},{y1} L{hx - nx:.2f},{hy - ny:.2f} Z", color)


DOT_ARROW = (0.86, 0.85)


def chev_arrow(x0, y0, x1, y1, color=G, lw=0.86, arm=0.65, dash=None):
    """Straight shaft with an open chevron head; (x1, y1) is the tip."""
    ang = math.atan2(y1 - y0, x1 - x0)
    ux, uy = math.cos(ang), math.sin(ang)
    line([(x0, y0), (x1 - 0.5 * ux, y1 - 0.5 * uy)], color, lw, dash)
    pts = []
    for s in (1, -1):
        bx, by = x1 - 3.09 * ux, y1 - 3.09 * uy
        pts.append((bx - s * 1.7 * uy, by + s * 1.7 * ux))
    poly(
        f"M{pts[0][0]:.2f},{pts[0][1]:.2f} L{x1},{y1} L{pts[1][0]:.2f},{pts[1][1]:.2f}",
        None, color, arm, None, "round",
    )


def squiggle(xa, xb, cy, amp, period, x_trough, color=G, lw=0.86):
    pts, x = [], xa
    while x <= xb + 1e-6:
        pts.append((round(x, 2), round(cy + amp * math.sin(2 * math.pi * (x - (x_trough - period / 4)) / period), 2)))
        x += 0.2
    line(pts, color, lw, cap="round")


def bullet(x, y):
    poly(f"M{x + 0.3},{y + 0.4} L{x + 2.3},{y + 1.95} L{x + 0.3},{y + 3.5}", None, "000000", 0.65, None, "round")


def icon(name, x, y, w, h, color=G):
    """Simplified vector stand-ins for the paper's small bitmap icons (drawn in a 10 x 10 box)."""
    st = f'fill="none" stroke="#{color}" stroke-width="0.75" stroke-linecap="round" stroke-linejoin="round"'
    body = ICONS[name].replace("STROKE", st).replace("INK", f'fill="#{color}"')
    add(f'<g transform="translate({x} {y}) scale({w / 10:.3f} {h / 10:.3f})">{body}</g>')


ICONS = {
    "db": '<ellipse cx="5" cy="2.4" rx="3.8" ry="1.5" STROKE/><path STROKE d="M1.2,2.4 V7.6 C1.2,8.5 2.9,9.2 5,9.2 C7.1,9.2 8.8,8.5 8.8,7.6 V2.4 M1.2,5 C1.2,5.9 2.9,6.6 5,6.6 C7.1,6.6 8.8,5.9 8.8,5"/>',
    "retrieve": '<circle cx="4.4" cy="5.4" r="3.2" STROKE/><path STROKE d="M6.8,7.8 L9.3,9.5 M6.6,1.0 L7.2,2.4 L8.6,3 L7.2,3.6 L6.6,5 L6.0,3.6 L4.6,3 L6.0,2.4 Z"/>',
    "swap": '<path INK d="M1.2,4.6 L4.6,2.4 L4.2,5.2 Z M8.8,5.6 L5.4,7.8 L5.8,5.0 Z M4.8,6.4 L6.0,4 L7.2,4.6 L6.4,6.6 Z"/>',
    "globe": '<circle cx="5" cy="5" r="4.4" INK/><path fill="#FFFFFF" d="M2.2,3.6 C3.4,2.6 4.4,3.2 4.2,4.4 C3.8,5.4 2.6,5.6 2.0,5.0 Z M5.8,2.0 C7,2.2 8.2,3.4 7.4,4.2 C6.6,4.4 5.6,3.6 5.8,2.0 Z M5.2,6.2 C6.4,5.6 7.6,6.4 7.0,7.6 C6.2,8.2 5.0,7.6 5.2,6.2 Z"/>',
    "globe2": '<circle cx="5" cy="5" r="4.2" STROKE/><ellipse cx="5" cy="5" rx="1.8" ry="4.2" STROKE/><path STROKE d="M0.8,5 H9.2 M1.6,2.8 H8.4 M1.6,7.2 H8.4"/>',
    "exec": '<rect x="0.9" y="0.9" width="3.6" height="3.0" STROKE/><rect x="5.6" y="5.9" width="3.6" height="3.0" STROKE/><path STROKE d="M2.7,3.9 V7.4 H5.6 M4.5,2.4 H6.8 V5.9"/>',
    "user": '<circle cx="5" cy="3.0" r="2.2" STROKE/><path STROKE d="M1.3,9.4 C1.3,6.4 3.0,5.6 5,5.6 C7.0,5.6 8.7,6.4 8.7,9.4 Z"/>',
    "toolbox": '<rect x="0.9" y="3.3" width="8.2" height="5.6" rx="1" STROKE/><path STROKE d="M3.6,3.3 V1.8 H6.4 V3.3 M0.9,6 H9.1"/>',
    "docsearch": '<path STROKE d="M5.6,9.2 H2.2 V0.9 H7.4 L8.8,2.4 V4.2"/><circle cx="6.4" cy="6.6" r="2.0" STROKE/><path STROKE d="M7.8,8.0 L9.4,9.5"/>',
    "tools": '<path STROKE d="M1.4,8.6 L6.0,4.0 M8.6,1.4 L4.0,6.0 M1.2,1.2 L3.2,3.2 M6.8,6.8 L8.8,8.8"/><circle cx="2.2" cy="2.2" r="1.4" STROKE/><circle cx="7.8" cy="7.8" r="1.4" STROKE/>',
    "brain": '<path STROKE d="M5,1.2 V8.8 M5,2.2 C4,0.8 1.6,1.6 1.8,3.4 C0.8,4.2 1,5.8 1.8,6.4 C1.6,8.0 3.6,9.0 5,7.8 M5,2.2 C6,0.8 8.4,1.6 8.2,3.4 C9.2,4.2 9,5.8 8.2,6.4 C8.4,8.0 6.4,9.0 5,7.8"/>',
    "docpen": '<path STROKE d="M7.6,5.6 V2.2 H1.6 V9.0 H5.4 M3.0,4.0 H6.2 M3.0,5.6 H5.0 M3.0,7.2 H4.6 M9.2,4.8 L6.4,8.4 L5.4,9.0 L5.6,7.8 L8.4,4.2 Z"/>',
    "history": '<rect x="0.8" y="1.0" width="1.8" height="7.2" STROKE/><rect x="3.4" y="1.0" width="1.8" height="7.2" STROKE/><path STROKE d="M6.0,2.0 L7.6,1.6 L8.4,5.0"/><circle cx="7.6" cy="7.6" r="1.9" fill="#FFFFFF" stroke="#404040" stroke-width="0.6"/><path STROKE d="M7.6,6.6 V7.7 L8.3,8.1"/>',
    "tree": '<circle cx="1.4" cy="2.2" r="1.0" STROKE/><circle cx="1.4" cy="8" r="1.0" STROKE/><circle cx="1.4" cy="5.1" r="1.0" STROKE/><path STROKE d="M3.6,2.2 H9 M3.6,5.1 H9 M3.6,8 H9"/>',
    "braces": '<path STROKE d="M3.4,1.4 C2.2,1.4 2.4,2.6 2.4,3.6 C2.4,4.4 1.8,5 1.2,5 C1.8,5 2.4,5.6 2.4,6.4 C2.4,7.4 2.2,8.6 3.4,8.6 M6.6,1.4 C7.8,1.4 7.6,2.6 7.6,3.6 C7.6,4.4 8.2,5 8.8,5 C8.2,5 7.6,5.6 7.6,6.4 C7.6,7.4 7.8,8.6 6.6,8.6 M3.8,5.3 H4.0 M5,5.3 H5.2 M6.2,5.3 H6.4"/>',
    "cycle": '<path STROKE d="M8.6,4.4 C8.2,2.4 6.6,1.2 5,1.2 C3.4,1.2 2.2,2.0 1.6,3.2 M1.4,5.6 C1.8,7.6 3.4,8.8 5,8.8 C6.6,8.8 7.8,8.0 8.4,6.8"/><path INK d="M9.4,2.2 V5.4 H6.2 Z M0.6,7.8 V4.6 H3.8 Z"/>',
    "arm": '<path STROKE d="M1.2,9.0 H5.0 M3.0,9.0 L4.4,5.0 L7.6,2.4 M6.4,1.4 L8.8,3.6"/><circle cx="4.6" cy="5.0" r="0.9" STROKE/>',
    "browse": '<path STROKE d="M1.4,1.8 L2.6,3.0 M5,0.8 V2.4 M8.6,1.8 L7.4,3.0 M0.8,5 H2.4 M2.6,7 L3.6,6.2"/><path INK d="M4.2,4.0 L9.0,6.8 L6.8,7.2 L7.8,9.4 L6.8,9.8 L5.8,7.6 L4.2,9.0 Z"/>',
    "cart": '<path STROKE d="M0.8,1.6 H2.2 L3.4,6.6 H8.2 L9.0,3.0 H2.6"/><circle cx="4.0" cy="8.4" r="0.7" STROKE/><circle cx="7.6" cy="8.4" r="0.7" STROKE/><path d="M3.8,4.2 H8.4 L8.0,6.0 H4.2 Z" fill="#3CBFAE"/>',
    "code": '<rect x="0.8" y="1.4" width="8.4" height="7.2" rx="0.6" STROKE/><path STROKE d="M0.8,3.4 H9.2 M3.8,4.8 L2.6,6 L3.8,7.2 M6.2,4.8 L7.4,6 L6.2,7.2 M5.6,4.6 L4.4,7.4"/>',
    "picture": '<rect x="0.6" y="1.0" width="8.8" height="8.0" rx="0.8" fill="#35C0B0"/><path d="M0.6,8.2 L3.4,4.6 L5.2,6.8 L6.8,5.2 L9.4,8.2 V8.2 Z" fill="#1E8F86"/><circle cx="7.2" cy="3.4" r="0.9" fill="#BDEBE6"/>',
    "apis": '<path STROKE d="M1.0,3.0 H3.6 L4.4,2.0 H6.4 L7.2,3.0 H9.0 V8.6 H1.0 Z"/><circle cx="5" cy="6" r="1.4" STROKE/><path STROKE d="M5,4 V4.6 M5,7.4 V8 M3,6 H3.6 M6.4,6 H7"/>',
}

TEXTS = [
    (77.95, 152.39, 93.32, 7.55, '', 'Main Reasoning Process'),
    (470.38, 495.84, 94.18, 6.15, '', 'reasoning '),
    (511.32, 533.37, 94.18, 6.15, '', 'returned '),
    (461.38, 464.02, 97.17, 6.8, 'i', 'r'),
    (502.22, 504.49, 97.41, 6.8, 'i', 'I'),
    (470.38, 480.29, 99.65, 6.15, '', 'step'),
    (511.32, 522.77, 99.65, 6.15, '', 'info.'),
    (291.7, 318.27, 103.58, 5.98, '', 'Tool Index'),
    (354.11, 385.53, 103.72, 5.98, '', 'Environment'),
    (470.38, 487.64, 109.56, 6.15, '', 'search '),
    (511.32, 521.75, 109.56, 6.15, '', 'call '),
    (102.86, 137.65, 112.5, 6.39, 'b', 'User’s Tasks'),
    (461.0, 464.4, 112.52, 6.8, 'i', 'S'),
    (501.09, 505.62, 112.86, 6.8, 'i', 'C'),
    (286.74, 321.99, 113.83, 5.98, '', 'Tool Retriever'),
    (351.92, 386.52, 113.97, 5.98, '', 'Tool Executor'),
    (410.36, 440.44, 114.62, 6.15, '', 'End of Task'),
    (399.35, 403.49, 115.01, 6.8, 'i', 'E'),
    (470.38, 482.34, 115.03, 6.15, '', 'tools'),
    (511.32, 523.29, 115.03, 6.15, '', 'tools'),
    (183.25, 189.18, 115.13, 8.2, 'b', 'D'),
    (189.17, 201.92, 115.13, 6.56, 'b', 'EEP'),
    (201.91, 207.84, 115.13, 8.2, 'b', 'A'),
    (207.83, 226.42, 115.13, 6.56, 'b', 'GENT'),
    (226.42, 231.21, 115.13, 8.2, 'b', ': '),
    (91.45, 147.73, 123.54, 6.39, '', 'General/custom. tasks'),
    (167.91, 246.17, 124.23, 6.8, 'i', 'A General Reasoning Agent '),
    (511.32, 536.79, 124.87, 6.15, '', 'fold prev. '),
    (501.3, 505.45, 127.97, 6.8, 'i', 'F'),
    (427.92, 465.67, 129.92, 5.81, 'i', 'What if the task '),
    (511.32, 533.37, 130.34, 6.15, '', 'memory '),
    (91.45, 108.05, 131.74, 6.39, '', 'Movie'),
    (175.39, 237.0, 131.74, 6.8, 'i', 'with Scalable Toolsets'),
    (120.77, 143.42, 131.88, 6.39, '', 'Robotics'),
    (400.1, 402.74, 132.64, 6.8, 'i', 'r'),
    (270.02, 272.66, 132.88, 6.8, 'i', 'r'),
    (289.02, 292.42, 132.88, 6.8, 'i', 'S'),
    (309.12, 311.38, 132.88, 6.8, 'i', 'I'),
    (334.89, 337.53, 132.88, 6.8, 'i', 'r'),
    (373.88, 376.15, 132.88, 6.8, 'i', 'I'),
    (353.21, 357.74, 133.09, 6.8, 'i', 'C'),
    (421.56, 470.54, 135.39, 5.81, 'i', "doesn't go smoothly?"),
    (91.45, 107.34, 139.94, 6.39, '', 'Music'),
    (120.77, 145.16, 140.08, 6.39, '', 'Shopping'),
    (259.47, 294.04, 148.15, 5.81, 'i', 'First, I should '),
    (364.67, 409.29, 148.15, 5.81, 'i', 'Now I’ve achieved '),
    (312.14, 355.13, 148.18, 5.81, 'ic', "Ah, there's a tool "),
    (192.63, 242.02, 149.84, 6.15, '', 'Get Relevant Tools '),
    (461.84, 517.94, 150.03, 5.81, 'i', "I'm stuck here. Maybe I "),
    (259.47, 303.23, 153.61, 5.81, 'i', 'search for ... tools.'),
    (364.67, 400.64, 153.61, 5.81, 'i', 'the user’s goal.'),
    (312.14, 349.47, 153.65, 5.81, 'ic', '..., let me try it.'),
    (461.84, 521.39, 155.49, 5.81, 'i', 'should start a new round.'),
    (425.59, 429.74, 155.82, 6.8, 'i', 'F'),
    (444.94, 447.59, 155.82, 6.8, 'i', 'r'),
    (192.29, 240.82, 155.99, 6.15, '', 'with Tool Retriever'),
    (98.28, 144.79, 156.55, 6.39, 'b', 'Scalable Toolsets'),
    (91.45, 146.24, 167.39, 6.39, '', 'RapidAPI (16k tools)'),
    (491.64, 531.28, 170.36, 6.15, '', 'a reasoning step'),
    (256.43, 287.01, 172.99, 6.15, '', 'Start a New '),
    (192.54, 240.73, 173.06, 6.15, '', 'Call Tools and Get '),
    (306.23, 324.86, 173.72, 6.15, '', 'Folded '),
    (362.9, 385.63, 173.72, 6.15, '', 'Memory '),
    (417.65, 445.85, 173.72, 6.15, '', 'Interaction '),
    (91.45, 145.39, 175.59, 6.39, '', 'ToolHop (3.9k tools)'),
    (491.64, 525.99, 179.18, 6.15, '', 'multiple steps'),
    (197.6, 234.17, 179.21, 6.15, '', 'Env. Feedback'),
    (304.18, 325.37, 179.74, 6.15, '', 'Memory'),
    (353.61, 393.41, 179.74, 6.15, '', 'Folding Module'),
    (421.76, 440.21, 179.74, 6.15, '', 'History'),
    (262.75, 279.15, 180.38, 6.15, '', 'Round'),
    (91.45, 145.66, 183.79, 6.39, '', 'Custom. (1~1k tools)'),
    (491.64, 528.89, 187.62, 6.15, '', 'a new situation'),
    (77.95, 154.4, 205.7, 7.55, '', 'Memory Folding Module'),
    (291.7, 377.91, 205.94, 7.55, '', 'End-to-end RL with ToolPO'),
    (473.01, 528.03, 210.59, 6.39, 'b', 'Rollout Trajectories'),
    (393.65, 425.67, 220.71, 6.39, 'b', 'Tool Server'),
    (475.88, 477.22, 221.8, 3.45, 'i', 'r'),
    (486.26, 487.6, 221.8, 3.45, 'i', 'r'),
    (494.66, 496.96, 221.8, 3.45, 'i', 'C'),
    (504.25, 505.4, 221.8, 3.45, 'i', 'I'),
    (514.43, 515.77, 221.8, 3.45, 'i', 'r'),
    (523.06, 525.17, 221.8, 3.45, 'i', 'E'),
    (224.13, 267.82, 222.79, 6.39, 'b', 'Folded Memory'),
    (306.37, 335.93, 223.25, 6.15, '', 'User’s Task'),
    (94.13, 123.69, 228.68, 6.15, '', 'User’s Task'),
    (144.7, 189.66, 229.18, 6.8, 'b', 'Auxiliary LLM'),
    (369.68, 405.74, 230.75, 6.15, '', 'Tool Retriever'),
    (420.51, 450.42, 230.75, 6.15, '', 'Web Search'),
    (215.51, 262.43, 233.52, 5.98, 'b', 'Episode Memory: '),
    (341.75, 356.09, 235.46, 4.75, '', 'Rollout'),
    (215.51, 273.16, 239.91, 5.98, '', 'long-term task progress.'),
    (299.23, 333.58, 240.99, 6.15, 'b', 'Policy Model'),
    (504.43, 530.92, 241.55, 6.15, '', 'Tool Call. '),
    (470.98, 498.49, 241.74, 6.15, '', 'Task-level '),
    (369.68, 402.15, 242.78, 6.15, '', 'Robotic Env.'),
    (420.51, 454.86, 242.78, 6.15, '', 'Page Browser'),
    (157.23, 193.72, 244.69, 5.81, 'i', 'Parallel Mem.  '),
    (96.16, 124.36, 245.45, 6.15, '', 'Interaction '),
    (507.34, 526.48, 247.57, 6.15, '', 'Reward'),
    (298.99, 305.49, 247.62, 6.15, '', '(D'),
    (305.49, 314.24, 247.62, 4.92, '', 'EEP'),
    (314.24, 318.68, 247.62, 6.15, '', 'A'),
    (318.68, 331.8, 247.62, 4.92, '', 'GENT'),
    (331.8, 333.85, 247.62, 6.15, '', ')'),
    (215.51, 265.06, 247.67, 5.98, 'b', 'Working Memory: '),
    (474.4, 493.54, 247.76, 6.15, '', 'Reward'),
    (160.79, 187.21, 250.16, 5.81, 'i', 'Generation'),
    (100.27, 118.72, 251.33, 6.15, '', 'History'),
    (341.65, 355.44, 252.6, 4.75, '', 'Update'),
    (215.51, 267.87, 254.06, 5.98, '', 'short-term task status.'),
    (420.51, 457.25, 254.55, 6.15, '', 'Code Executor'),
    (369.79, 406.36, 254.84, 6.15, '', 'Shopping Env.'),
    (87.04, 88.38, 259.8, 3.45, 'i', 'r'),
    (97.16, 98.88, 259.8, 3.45, 'i', 'S'),
    (107.72, 108.87, 259.8, 3.45, 'i', 'I'),
    (117.9, 119.24, 259.8, 3.45, 'i', 'r'),
    (158.21, 190.97, 261.7, 5.81, 'i', 'LLM-friendly '),
    (215.51, 252.33, 261.82, 5.98, 'b', 'Tool Memory:'),
    (343.89, 356.34, 262.68, 4.75, '', 'Costly'),
    (504.57, 531.06, 262.68, 6.15, '', 'Tool Call. '),
    (472.86, 496.61, 262.81, 6.15, '', 'Full Seq. '),
    (297.17, 335.67, 263.26, 5.98, 'b', 'Tool Simulator'),
    (420.51, 447.0, 265.98, 6.15, '', 'Visual QA'),
    (369.79, 398.33, 266.36, 6.15, '', 'Rapid APIs'),
    (158.31, 189.45, 267.17, 5.81, 'i', 'Data Schema'),
    (107.72, 108.87, 267.19, 3.45, 'i', 'I'),
    (97.33, 98.67, 267.22, 3.45, 'i', 'r'),
    (86.66, 88.77, 267.26, 3.45, 'i', 'F'),
    (117.42, 119.72, 267.36, 3.45, 'i', 'C'),
    (215.51, 266.19, 268.21, 5.98, '', 'tool using experence.'),
    (503.71, 530.36, 268.69, 6.15, '', 'Advantage'),
    (470.64, 497.29, 268.82, 6.15, '', 'Advantage'),
    (296.04, 336.83, 269.41, 5.98, '', '(Auxiliary LLM)'),
    (341.63, 358.6, 270.2, 4.75, '', 'Unstable'),
]

# ------------------------------------------------------------------ frames and tabs
add(f'<rect x="{X0}" y="{Y0}" width="{W}" height="{H}" fill="#FFFFFF"/>')
rect(72.65, 84.85, 539.05, 194.15, 1.85, "FFFFFF", G, 0.9, DF, first=88.17)
rect(72.55, 197.35, 282.95, 280.55, 1.8, "FFFFFF", "0B3D91", 0.9, DF, first=85.32)
rect(286.35, 197.45, 539.05, 280.75, 1.8, "FFFFFF", "794B9B", 0.9, DF, first=299.07)
poly("M72.75,84.85 L168.76,84.95 L157.93,97.46 L72.75,97.39 Z", "F2F2F2")
poly("M72.68,197.43 L171.53,197.53 L160.38,209.94 L72.68,209.87 Z", "F5F8FF")
poly("M286.48,197.65 L395.27,197.76 L383.0,210.16 L286.48,210.09 Z", "F8F3FB")

# ------------------------------------------------------------------ main reasoning: left column
for y0, y1 in ((104.63, 144.07), (148.73, 188.07)):
    rect(82.73, y0, 150.57, y1, 2.1, "FFFFFF", "808080", 0.85, D2, first=90.94)
for y0 in (104.85, 148.9):
    poly(f"M82.94,{y0 + 10.75:.2f} V{y0 + 1.72:.2f} Q82.94,{y0} 84.74,{y0} H148.81 Q150.61,{y0} 150.61,{y0 + 1.72:.2f} V{y0 + 10.75:.2f} Z", "ECECEC")
for x, y in ((86.5, 119.4), (86.5, 127.6), (86.5, 135.8), (115.8, 127.7), (115.8, 135.9), (86.5, 163.2), (86.5, 171.5), (86.5, 179.7)):
    bullet(x, y)
chev_arrow(150.93, 168.14, 160.19, 168.14)
chev_arrow(150.93, 124.33, 160.19, 124.33)

# DeepAgent box and its two sub-boxes
rect(161.11, 99.35, 251.26, 189.09, 3.2, "FFFFFF", G, 0.7, DD, first=173.73)
rect(165.05, 104.11, 247.4, 137.09, 2.21, "F5F8FF", "0B3D91", 0.9, D2, first=172.89)
rect(173.78, 141.27, 245.76, 160.89, 2.13, "F4F9F1", "548235", 0.7, D1, first=181.89)
rect(173.48, 164.45, 245.69, 184.02, 2.05, "F8F3FB", "794B9B", 0.7, D1, first=181.53)
for dy, col in ((0, "548235"), (23.3, "794B9B")):
    line([(166.69, 143.07 + dy), (166.69, 150.91 + dy)], col, 0.69, (2.05, 0.68))
    line([(166.69, 150.91 + dy), (173.0, 150.91 + dy)], col, 0.69, (2.05, 0.68))
    poly(f"M170.3,{149.17 + dy:.2f} L173.34,{150.91 + dy:.2f} L170.3,{152.65 + dy:.2f}", None, col, 0.6, None, "round")

# ------------------------------------------------------------------ main reasoning: trajectory
squiggle(251.2, 265.4, 130.48, 1.7, 5.0, 253.0, lw=0.6)
squiggle(316.0, 330.4, 130.48, 1.7, 5.0, 318.2, lw=0.6)
squiggle(381.0, 395.4, 130.48, 1.7, 5.0, 383.2, lw=0.6)
for x0, x1 in ((276.76, 284.94), (341.63, 349.81)):
    tri_arrow(x0, 130.84, x1, 130.84)
tri_arrow(296.31, 130.84, 304.49, 130.84)
tri_arrow(361.08, 130.84, 369.26, 130.84)
tri_arrow(407.01, 130.84, 417.13, 130.84, dotted=True)
tri_arrow(290.72, 124.79, 290.72, 117.77, "548235")
tri_arrow(310.27, 118.12, 310.27, 125.14, "548235")
tri_arrow(355.49, 124.79, 355.49, 117.77, "794B9B")
tri_arrow(375.04, 118.12, 375.04, 125.14, "794B9B")
tri_arrow(401.43, 125.03, 401.43, 118.79)

rect(274.39, 95.58, 326.25, 117.81, 2.46, "F4F9F1", "548235", 0.7, D1, first=281.0)
rect(338.66, 95.5, 390.62, 117.81, 2.46, "F8F3FB", "794B9B", 0.7, D1, first=346.0)

NODES = [
    (271.35, 130.85, 11.66, "F2F2F2"), (290.74, 130.85, 11.66, "A9D18E"), (310.3, 130.85, 11.66, "F2F2F2"),
    (336.2, 130.85, 11.66, "F2F2F2"), (355.5, 130.85, 11.66, "C1A9D5"), (375.05, 130.85, 11.66, "F2F2F2"),
    (401.45, 130.6, 11.66, "F2F2F2"), (401.45, 113.0, 11.66, "C6C6C6"),
    (462.7, 95.1, 11.6, "F2F2F2"), (462.7, 110.5, 11.6, "A9D18E"), (503.4, 95.4, 11.6, "F2F2F2"),
    (503.4, 110.6, 11.6, "C1A9D5"), (503.4, 125.9, 11.6, "9CB4E0"),
    (427.7, 153.8, 11.6, "9CB4E0"), (446.3, 153.8, 11.6, "F2F2F2"),
]
for cx, cy, d, fill in NODES:
    circle(cx, cy, d, fill)

# thought bubbles
poly("M257.45,154.09 C257.45,155.36 258.47,156.42 259.68,156.42 L302.25,156.42 C303.46,156.42 304.48,155.36 304.48,154.09 L304.48,144.69 C304.48,143.43 303.46,142.37 302.25,142.37 L277.06,142.37 L272.79,139.36 L270.55,142.54 L259.68,142.37 C258.47,142.37 257.45,143.43 257.45,144.69 Z", "F6F6F6", G, 0.7, DD)
poly("M356.67,154.09 C356.67,155.36 355.64,156.42 354.48,156.42 L312.24,156.42 C311.08,156.42 310.05,155.36 310.05,154.09 L310.05,144.69 C310.05,143.43 311.08,142.37 312.24,142.37 L330.32,142.58 L334.93,139.33 L336.98,142.47 L354.48,142.37 C355.64,142.37 356.67,143.43 356.67,144.69 Z", "F6F6F6", G, 0.7, DD)
poly("M411.11,154.09 C411.11,155.36 410.06,156.42 408.79,156.42 L364.63,156.42 C363.37,156.42 362.31,155.36 362.31,154.09 L362.31,144.69 C362.31,143.43 363.37,142.37 364.63,142.37 L390.74,142.37 L397.27,139.7 L397.51,142.54 L408.79,142.37 C410.06,142.37 411.11,143.43 411.11,144.69 L411.11,154.09 Z", "F6F6F6", G, 0.7, DD)
poly("M520.43,158.38 C521.93,158.38 523.2,157.29 523.2,155.96 L523.2,146.22 C523.2,144.88 521.93,143.79 520.43,143.79 L462.05,143.79 C460.5,143.79 459.23,144.88 459.23,146.22 L459.23,151.41 L454.91,153.29 L459.23,154.49 L459.23,155.96 C459.23,157.29 460.5,158.38 462.05,158.38 Z", "F6F6F6", G, 0.7, DD)
rect(417.12, 124.45, 475.03, 137.41, 1.72, "F7F7F7", G, 0.7, DOT)

# fold branch
tri_arrow(441.29, 153.78, 433.11, 153.78)
tri_arrow(446.3, 137.8, 446.3, 147.91, dotted=True)
chev_arrow(427.67, 159.54, 427.67, 167.3)

# legend
tri_arrow(480.94, 168.95, 489.12, 168.95)
squiggle(479.6, 489.2, 177.79, 1.7, 4.25, 481.2, lw=0.6)
tri_arrow(480.7, 186.09, 488.88, 186.09, dotted=True)

# memory loop row
for x0, y0, x1, y1, first in ((404.55, 167.76, 449.7, 182.12, 414.81), (341.22, 167.76, 396.94, 182.12, None), (288.33, 167.76, 333.53, 182.12, None)):
    rect(x0, y0, x1, y1, 1.97, "F5F8FF", "0B3D91", 0.7, D1, first=first)
chev_arrow(404.55, 174.98, 397.3, 174.98)
chev_arrow(341.22, 174.98, 333.9, 174.98)
chev_arrow(288.13, 174.95, 251.7, 174.95)

# ------------------------------------------------------------------ memory folding module
rect(80.95, 238.45, 127.15, 272.75, 2.2, "FFFFFF", "0B3D91", 0.7, D1, first=88.65)
poly("M85.23,238.39 H122.89 C125.25,238.38 127.16,240.29 127.15,242.66 V253.73 H80.97 V242.66 C80.99,240.29 82.91,238.38 85.23,238.39 Z", "F5F8FF")
rect(80.97, 220.5, 127.16, 233.49, 1.48, "F7F7F7", G, 0.7, D1, first=89.25)
chev_arrow(127.11, 226.79, 134.5, 226.79)
chev_arrow(127.18, 255.13, 134.5, 255.13)
rect(134.45, 214.9, 199.25, 273.33, 2.13, "FFFFFF", G, 0.7, DD)
rect(138.68, 219.52, 195.73, 235.06, 1.07, "F5F8FF", "0B3D91", 0.7, D1)
for y0, y1 in ((238.62, 252.18), (255.62, 269.23)):
    rect(144.29 if y0 < 250 else 143.97, y0, 194.08, y1, 1.48, "F7F7F7", "808080", 0.7, D1)
for dy in (0, 17.26):
    line([(139.4, 239.5 + dy), (139.4, 245.45 + dy)], "808080", 0.68, (2.05, 0.68))
    line([(139.4, 245.45 + dy), (143.4, 245.45 + dy)], "808080", 0.68, (2.05, 0.68))
    poly(f"M141.1,{243.75 + dy:.2f} L143.86,{245.49 + dy:.2f} L141.1,{247.22 + dy:.2f}", None, "808080", 0.6, None, "round")
rect(206.85, 214.75, 275.35, 272.85, 2.2, "FFFFFF", "0B3D91", 0.7, D1, first=216.16)
poly("M208.93,214.93 H273.4 C274.48,214.93 275.36,215.81 275.37,216.9 V226.74 H206.96 V216.9 C206.94,215.81 207.82,214.93 208.93,214.93 Z", "F5F8FF")
for y in (229.7, 243.8, 258.0):
    bullet(210.4, y)
for y in (235.27, 249.21, 263.16):
    chev_arrow(199.23, y, 206.5, y)

# trajectory miniature (bottom-left of the module)
for x0, x1, y in ((90.64, 95.02, 258.56), (100.83, 105.61, 258.56), (111.0, 115.8, 265.92), (90.54, 95.33, 265.92)):
    line([(x0, y), (x1, y)], G, 0.41)
line([(121.55, 258.58), (123.98, 258.58), (123.98, 265.92), (121.66, 265.92)], "595959", 0.41)
squiggle(111.3, 115.5, 258.58, 0.7, 2.0, 112.0, G, 0.41)
squiggle(101.0, 105.3, 265.85, 0.7, 2.0, 101.7, G, 0.41)
for cx, cy, fill in ((87.7, 258.6, "F2F2F2"), (98.0, 258.6, "A9D18E"), (108.3, 258.6, "F2F2F2"), (118.6, 258.6, "F2F2F2"),
                     (87.7, 266.0, "9CB4E0"), (98.0, 266.0, "F2F2F2"), (108.3, 266.0, "F2F2F2"), (118.6, 265.9, "C1A9D5")):
    circle(cx, cy, 5.8, fill, 0.3)

# ------------------------------------------------------------------ ToolPO panel
rect(293.24, 215.07, 339.44, 228.05, 1.39, "F7F7F7", G, 0.7, D1)
chev_arrow(316.43, 227.87, 316.43, 233.7)
rect(293.34, 233.88, 339.52, 251.27, 1.97, "F5F8FF", "0B3D91", 0.7, D1, first=303.4)
rect(293.34, 255.91, 339.52, 273.35, 1.8, "F8F3FB", "794B9B", 0.7, D1, first=303.1)
chev_arrow(358.7, 264.31, 340.1, 264.31)
circle(359.62, 264.38, 2.0, "FFFFFF", 0.45, G)

# Tool Server panel and pills (soft shadows approximate the paper's bitmaps)
for g, o in ((1.2, 0.05), (0.8, 0.07), (0.4, 0.09)):
    rect(357.0 - g + 0.5, 213.5 - g + 0.8, 463.4 + g + 0.5, 274.2 + g + 1.0, 2.5 + g, "000000", op=o)
add('<linearGradient id="srv" x1="0" y1="0" x2="0" y2="1"><stop offset="0.2" stop-color="#F9F9F9"/><stop offset="0.45" stop-color="#F8F3F9"/></linearGradient>')
add('<rect x="357.0" y="213.5" width="106.4" height="60.7" rx="2.5" fill="url(#srv)"/>')
PILLS = [(359.8, 224.3), (359.8, 236.5), (359.8, 248.4), (359.8, 259.8), (410.2, 224.3), (410.2, 236.2), (410.2, 247.9), (410.2, 259.5)]
for px, py in PILLS:
    rect(px + 0.2, py + 0.9, px + 48.8 + 0.2, py + 9.9, 1.4, "A09BA4", op=0.55)
    rect(px, py, px + 48.8, py + 9.0, 1.4, "F1E4F6")
chev_arrow(463.18, 221.52, 469.0, 221.52)
chev_arrow(469.1, 264.07, 462.9, 264.07) if False else chev_arrow(469.1, 264.07, 463.3, 264.07)

# rollout trajectories and rewards
for dx, dy in ((0.0, 0.0), (-0.88, -0.98), (-1.7, -1.97)):
    rect(472.38 + dx, 216.65 + dy, 531.48 + dx, 229.12 + dy, 1.89, "F8F3FB", "C1A9D5", 0.4)
for x0, x1, y, fill in ((476.55, None, 220.62, "F2F2F2"),):
    pass
for x0, x1 in ((489.28, 492.79), (498.39, 501.9), (517.83, 521.34)):
    line([(x0, 220.62), (x1, 220.62)], G, 0.41)
squiggle(479.6, 484.0, 220.65, 0.7, 2.0, 480.3, G, 0.41)
squiggle(507.8, 512.2, 220.65, 0.7, 2.0, 508.5, G, 0.41)
for cx, fill in ((476.55, "F2F2F2"), (486.95, "F2F2F2"), (495.8, "C1A9D5"), (504.8, "F2F2F2"), (515.1, "F2F2F2"), (524.1, "C6C6C6")):
    circle(cx, 220.62, 5.8, fill, 0.3)
for cx in (483.99, 516.74):
    chev_arrow(cx, 229.15, cx, 235.0)
    chev_arrow(cx, 250.49, cx, 256.4)
REW = [(467.3, 234.6, 501.6, 252.4), (500.2, 234.4, 534.6, 252.2), (467.3, 255.7, 501.6, 273.5), (500.2, 255.5, 534.8, 273.3)]
for x0, y0, x1, y1 in REW:
    rect(x0 + 1.0, y0 + 1.6, x1 - 1.0, y1 - 0.6, 1.4, "A1A1A1", op=0.4)
    rect(x0 + 0.9, y0 + 1.1, x1 - 2.0, y1 - 1.8, 1.4, "F9F1FC")

# ------------------------------------------------------------------ icons
ICON_LIST = [
    ("globe2", 411.8, 224.9, 8.1, 8.0), ("browse", 411.7, 236.7, 8.2, 8.2), ("code", 411.7, 248.5, 8.2, 8.2), ("picture", 411.6, 259.9, 8.4, 8.4),
    ("cart", 361.4, 248.9, 8.2, 8.3), ("arm", 361.4, 236.7, 8.2, 8.2), ("retrieve", 361.4, 224.8, 8.2, 8.2), ("apis", 361.4, 260.4, 8.2, 8.3),
    ("docsearch", 176.4, 143.6, 14.1, 14.1), ("db", 280.7, 97.2, 8.9, 8.9), ("retrieve", 276.5, 107.0, 9.4, 9.4),
    ("swap", 301.0, 104.0, 5.6, 5.4), ("swap", 365.8, 104.1, 5.6, 5.4), ("globe", 343.4, 97.6, 8.8, 8.8), ("exec", 341.5, 107.2, 9.4, 9.4),
    ("history", 407.7, 169.7, 10.4, 10.3), ("brain", 292.2, 169.8, 10.2, 10.2), ("docpen", 343.5, 170.0, 9.8, 9.8),
    ("user", 91.7, 105.8, 9.4, 9.4), ("toolbox", 86.8, 149.3, 9.8, 9.8), ("tools", 177.9, 168.8, 11.3, 11.4),
    ("user", 83.4, 221.1, 10.9, 10.9), ("history", 83.6, 240.3, 11.9, 11.9), ("brain", 212.1, 215.6, 10.2, 10.2),
    ("tree", 147.6, 240.8, 10.0, 9.4), ("braces", 146.7, 257.7, 9.4, 9.3), ("user", 295.7, 215.7, 10.9, 10.9), ("cycle", 342.8, 236.5, 11.3, 11.3),
]
for name, x, y, w, h in ICON_LIST:
    icon(name, x, y, w, h)

# ------------------------------------------------------------------ text
STYLE = {"": ("normal", "normal"), "b": ("normal", "bold"), "i": ("italic", "normal"), "bi": ("italic", "bold"), "ic": ("italic", "normal")}
for x0, x1, base, size, st, content in TEXTS:
    style, weight = STYLE[st]
    fam = "Constantia,Georgia,Times New Roman,serif" if st.endswith("c") else FONT
    add(
        f'<text x="{x0}" y="{base}" textLength="{x1 - x0:.2f}" lengthAdjust="spacingAndGlyphs" '
        f'font-family="{fam}" font-size="{size}" font-style="{style}" font-weight="{weight}" '
        f'fill="#000000" xml:space="preserve">{escape(content)}</text>'
    )



def publish(svg):
    """Use a fresh browser profile to print SVG text and paths into a PDF."""
    import os
    import re
    import shutil
    import subprocess
    import tempfile

    import pymupdf

    root = Path(__file__).resolve().parent
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium",
        "chromium-browser",
        "google-chrome",
        "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    width = W / 72
    height = H / 72
    css = (
        f"@page {{ size: {width}in {height}in; margin:0 }}"
        "html,body { margin:0; overflow:hidden }"
        f"svg {{ display:block; width:{width}in; height:{height}in }}"
    )
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(
            f'<!doctype html><meta charset="utf-8"><style>{css}</style>{clean}', encoding="utf-8"
        )
        pdf = temp / "figure.pdf"
        result = subprocess.run(
            [
                browser,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--disable-background-networking",
                "--no-pdf-header-footer",
                f"--user-data-dir={temp / 'profile'}",
                f"--print-to-pdf={pdf}",
                html.as_uri(),
            ],
            capture_output=True,
            timeout=90,
            check=False,
        )
        if not pdf.exists():
            raise RuntimeError(result.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0} {Y0} {W} {H}" width="{W}pt" height="{H}pt">'
    + "".join(parts)
    + "</svg>"
)
publish(svg)
