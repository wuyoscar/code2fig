# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""PEARL, Figure 2: training recipe (cached adversarial rollouts, SFT warmup, batched rollouts).
https://arxiv.org/abs/2611.05358v1

Run `uv run draw.py`. Writes figure.svg and figure.pdf beside this file.
Needs a Chromium-based browser for the PDF step (set FIG_CHROME to override).

Independent redraw of the printed figure. Geometry, colours, line widths, text
and baselines are measured from the paper's vector PDF (page points, origin at
the figure's upper left) and stored below as data. Labels are live text; shapes
are vector paths. Substitute fonts: Nimbus Sans -> Helvetica/Arial, Computer Modern math -> STIX Two Text, Dingbats -> Arial Unicode MS.
Each label is pinned to its measured width with SVG textLength.
"""

from html import escape
from pathlib import Path

W, H = 396.01, 190.01

# Static TrueType subsets of STIX Two Text and Math (The STIX Fonts Project Authors, SIL Open Font
# License 1.1) with only the math glyphs used here. The installed variable and
# CFF versions print as Type 3.
STIX = (
    "@font-face{font-family:'STIX Two Text';font-style:normal;src:url(data:font/ttf;base64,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)}"
    "@font-face{font-family:'STIX Two Math';src:url(data:font/ttf;base64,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)}"
    "@font-face{font-family:'STIX Two Text';font-style:italic;src:url(data:font/ttf;base64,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)}"
)

# source font -> (CSS family, weight, style)
FONTS = {
    'NimbusSanL-Regu': ("Helvetica,Arial,'Liberation Sans',sans-serif", 400, 'normal'),
    'NimbusSanL-Bold': ("Helvetica,Arial,'Liberation Sans',sans-serif", 700, 'normal'),
    'NimbusSanL-ReguItal': ("Helvetica,Arial,'Liberation Sans',sans-serif", 400, 'italic'),
    'CMMI7': ("'STIX Two Text','Times New Roman',serif", 400, 'italic'),
    'CMSY7': ("'STIX Two Math','Apple Symbols','Times New Roman',serif", 400, 'normal'),
    'EURM7': ("'STIX Two Text','Times New Roman',serif", 400, 'normal'),
    'Dingbats': ("'Arial Unicode MS','DejaVu Sans','Zapf Dingbats','Segoe UI Symbol',sans-serif", 400, 'normal'),
}

PATHS = [  # (d, fill, fill_opacity, stroke, stroke_opacity, width, dash, cap, join, evenodd)
    ('M16.49 125.04L16.49 146.54C16.49 148.12 17.78 149.41 19.37 149.41L134.83 149.41C136.42 149.41 137.7 148.12 137.7 146.54L137.7 125.04C137.7 123.46 136.42 122.17 134.83 122.17L19.37 122.17C17.78 122.17 16.49 123.46 16.49 125.04Z', 'fbece8', 0.45, 'efb4a8', 0.45, 0.574, None, 0, 0, False),
    ('M14.59 123.14L14.59 144.63C14.59 146.22 15.87 147.5 17.46 147.5L132.93 147.5C134.51 147.5 135.8 146.22 135.8 144.63L135.8 123.14C135.8 121.55 134.51 120.26 132.93 120.26L17.46 120.26C15.87 120.26 14.59 121.55 14.59 123.14Z', 'fbece8', 0.75, 'efb4a8', 0.75, 0.574, None, 0, 0, False),
    ('M12.68 121.23L12.68 142.72C12.68 144.31 13.97 145.59 15.55 145.59L131.02 145.59C132.61 145.59 133.89 144.31 133.89 142.72L133.89 121.23C133.89 119.64 132.61 118.36 131.02 118.36L15.55 118.36C13.97 118.36 12.68 119.64 12.68 121.23Z', 'fbece8', 1.0, 'eca799', 1.0, 0.574, None, 0, 0, False),
    ('M16.49 158.27L16.49 186.85C16.49 188.43 17.78 189.72 19.37 189.72L134.83 189.72C136.42 189.72 137.7 188.43 137.7 186.85L137.7 158.27C137.7 156.69 136.42 155.4 134.83 155.4L19.37 155.4C17.78 155.4 16.49 156.69 16.49 158.27Z', 'fbece8', 0.45, 'efb4a8', 0.45, 0.574, None, 0, 0, False),
    ('M14.59 156.37L14.59 184.94C14.59 186.53 15.87 187.81 17.46 187.81L132.93 187.81C134.51 187.81 135.8 186.53 135.8 184.94L135.8 156.37C135.8 154.78 134.51 153.49 132.93 153.49L17.46 153.49C15.87 153.49 14.59 154.78 14.59 156.37Z', 'fbece8', 0.75, 'efb4a8', 0.75, 0.574, None, 0, 0, False),
    ('M12.68 154.46L12.68 183.03C12.68 184.62 13.97 185.91 15.55 185.91L131.02 185.91C132.61 185.91 133.89 184.62 133.89 183.03L133.89 154.46C133.89 152.87 132.61 151.59 131.02 151.59L15.55 151.59C13.97 151.59 12.68 152.87 12.68 154.46Z', 'fbece8', 1.0, 'eca799', 1.0, 0.574, None, 0, 0, False),
    ('M13.5 7.22C13.5 4.37 11.18 2.05 8.32 2.05C5.46 2.05 3.15 4.37 3.15 7.22C3.15 10.08 5.46 12.4 8.32 12.4C11.18 12.4 13.5 10.08 13.5 7.22Z', '2b2d33', 1.0, None, None, None, None, 0, 0, False),
    ('M54.98 22.07L3.06 22.07C1.48 22.07 0.19 23.36 0.19 24.94L0.19 45.07C0.19 46.66 1.48 47.95 3.06 47.95L54.98 47.95C56.57 47.95 57.86 46.66 57.86 45.07L57.86 24.94C57.86 23.36 56.57 22.07 54.98 22.07Z', 'fbece8', 1.0, 'e4826e', 1.0, 0.383, None, 0, 0, False),
    ('M73.42 24.11H79.96V30.65H73.42Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M79.96 24.11H86.5V30.65H79.96Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M86.5 24.11H93.03V30.65H86.5Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M93.03 24.11H99.57V30.65H93.03Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M99.57 24.11H106.11V30.65H99.57Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M106.11 24.11H112.65V30.65H106.11Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M112.65 24.11H119.18V30.65H112.65Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M119.18 24.11H125.72V30.65H119.18Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M125.72 24.11H132.26V30.65H125.72Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M132.26 24.11H138.8V30.65H132.26Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M138.8 24.11H145.33V30.65H138.8Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M73.42 31.74H79.96V38.28H73.42Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M79.96 31.74H86.5V38.28H79.96Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M86.5 31.74H93.03V38.28H86.5Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M93.03 31.74H99.57V38.28H93.03Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M99.57 31.74H106.11V38.28H99.57Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M106.11 31.74H112.65V38.28H106.11Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M112.65 31.74H119.18V38.28H112.65Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M119.18 31.74H125.72V38.28H119.18Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M125.72 31.74H132.26V38.28H125.72Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M73.42 39.37H79.96V45.9H73.42Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M79.96 39.37H86.5V45.9H79.96Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M86.5 39.37H93.03V45.9H86.5Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M93.03 39.37H99.57V45.9H93.03Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M99.57 39.37H106.11V45.9H99.57Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M106.11 39.37H112.65V45.9H106.11Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M112.65 39.37H119.18V45.9H112.65Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M119.18 39.37H125.72V45.9H119.18Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M125.72 39.37H132.26V45.9H125.72Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M132.26 39.37H138.8V45.9H132.26Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M58.05 35.01L66.85 35.01', None, None, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M69.91 35.01L65.68 33.37L67.09 35.01L65.68 36.65L69.91 35.01Z', '55575c', 1.0, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M87.59 48.08L87.59 55.13', None, None, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M87.59 58.19L89.23 53.96L87.59 55.37L85.94 53.96L87.59 58.19Z', '55575c', 1.0, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M168.08 60.63L7.67 60.63C6.08 60.63 4.8 61.91 4.8 63.5L4.8 93.71C4.8 95.29 6.08 96.58 7.67 96.58L168.08 96.58C169.66 96.58 170.95 95.29 170.95 93.71L170.95 63.5C170.95 61.91 169.66 60.63 168.08 60.63Z', 'f7f8fa', 1.0, 'cbd0d7', 1.0, 0.574, None, 0, 0, False),
    ('M87.59 97.11L87.59 104.16', None, None, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M87.59 107.22L89.23 102.99L87.59 104.4L85.94 102.99L87.59 107.22Z', '55575c', 1.0, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M39.37 130.61H45.91V137.15H39.37Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M45.91 130.61H52.45V137.15H45.91Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M52.45 130.61H58.99V137.15H52.45Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M58.99 130.61H65.52V137.15H58.99Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M65.52 130.61H72.06V137.15H65.52Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M72.06 130.61H78.6V137.15H72.06Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M39.37 137.42H45.91V143.96H39.37Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M45.91 137.42H52.45V143.96H45.91Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M52.45 137.42H58.99V143.96H52.45Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M39.37 163.84H45.91V170.38H39.37Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M45.91 163.84H52.45V170.38H45.91Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M39.37 170.65H45.91V177.19H39.37Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M45.91 170.65H52.45V177.19H45.91Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M52.45 170.65H58.99V177.19H52.45Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M58.99 170.65H65.52V177.19H58.99Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M65.52 170.65H72.06V177.19H65.52Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M72.06 170.65H78.6V177.19H72.06Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M78.6 170.65H85.14V177.19H78.6Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M39.37 177.46H45.91V184H39.37Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M45.91 177.46H52.45V184H45.91Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M52.45 177.46H58.99V184H52.45Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M58.99 177.46H65.52V184H58.99Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M65.52 177.46H72.06V184H65.52Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M197.36 7.22C197.36 4.37 195.04 2.05 192.18 2.05C189.32 2.05 187.01 4.37 187.01 7.22C187.01 10.08 189.32 12.4 192.18 12.4C195.04 12.4 197.36 10.08 197.36 7.22Z', '2b2d33', 1.0, None, None, None, None, 0, 0, False),
    ('M278.66 17.03L189.05 17.03C187.47 17.03 186.18 18.32 186.18 19.9L186.18 33.77C186.18 35.36 187.47 36.64 189.05 36.64L278.66 36.64C280.24 36.64 281.53 35.36 281.53 33.77L281.53 19.9C281.53 18.32 280.24 17.03 278.66 17.03Z', 'f7f8fa', 1.0, 'a0a0a3', 1.0, 0.383, '2.87 2.87', 0, 0, False),
    ('M375.63 17.03L286.02 17.03C284.43 17.03 283.15 18.32 283.15 19.9L283.15 33.77C283.15 35.36 284.43 36.64 286.02 36.64L375.63 36.64C377.21 36.64 378.5 35.36 378.5 33.77L378.5 19.9C378.5 18.32 377.21 17.03 375.63 17.03Z', 'f7f8fa', 1.0, 'a0a0a3', 1.0, 0.383, '2.87 2.87', 0, 0, False),
    ('M197.36 45.9C197.36 43.04 195.04 40.73 192.18 40.73C189.32 40.73 187.01 43.04 187.01 45.9C187.01 48.76 189.32 51.08 192.18 51.08C195.04 51.08 197.36 48.76 197.36 45.9Z', '2b2d33', 1.0, None, None, None, None, 0, 0, False),
    ('M375.09 54.36L190.16 54.36C188.58 54.36 187.29 55.65 187.29 57.23L187.29 156.36C187.29 157.94 188.58 159.23 190.16 159.23L375.09 159.23C376.67 159.23 377.96 157.94 377.96 156.36L377.96 57.23C377.96 55.65 376.67 54.36 375.09 54.36Z', 'f7f8fa', 1.0, 'cbd0d7', 1.0, 0.574, None, 0, 0, False),
    ('M192.45 69.2L192.45 100.5C192.45 102.09 193.74 103.38 195.33 103.38L369.35 103.38C370.94 103.38 372.23 102.09 372.23 100.5L372.23 69.2C372.23 67.62 370.94 66.33 369.35 66.33L195.33 66.33C193.74 66.33 192.45 67.62 192.45 69.2Z', 'ffffff', 1.0, 'cbd0d7', 1.0, 0.574, None, 0, 0, False),
    ('M219.15 77.23H225.68V83.76H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M230.04 77.23H236.58V83.76H230.04Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M236.58 77.23H243.12V83.76H236.58Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M243.12 77.23H249.65V83.76H243.12Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M249.65 77.23H256.19V83.76H249.65Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M256.19 77.23H262.73V83.76H256.19Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 77.23H269.27V83.76H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 77.23H275.8V83.76H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M275.8 77.23H282.34V83.76H275.8Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M282.34 77.23H288.88V83.76H282.34Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M288.88 77.23H295.42V83.76H288.88Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 77.23C316.96 77.47 317.34 78.04 317.34 78.86C317.34 79.68 317.73 80.25 318.3 80.5C317.73 80.74 317.34 81.31 317.34 82.13L317.34 82.13C317.34 82.95 316.96 83.52 316.39 83.76', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M219.15 84.85H225.68V91.39H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M225.68 84.85H232.22V91.39H225.68Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M232.22 84.85H238.76V91.39H232.22Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M238.76 84.85H245.3V91.39H238.76Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M245.3 84.85H251.83V91.39H245.3Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M251.83 84.85H258.37V91.39H251.83Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 84.85H269.27V91.39H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 84.85H275.8V91.39H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M275.8 84.85H282.34V91.39H275.8Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M282.34 84.85H288.88V91.39H282.34Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M288.88 84.85H295.42V91.39H288.88Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 84.85C316.96 85.1 317.34 85.67 317.34 86.49C317.34 87.3 317.73 87.88 318.3 88.12C317.73 88.37 317.34 88.94 317.34 89.76L317.34 89.76C317.34 90.57 316.96 91.15 316.39 91.39', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M219.15 92.48H225.68V99.02H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M225.68 92.48H232.22V99.02H225.68Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M232.22 92.48H238.76V99.02H232.22Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M243.12 92.48H249.65V99.02H243.12Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M249.65 92.48H256.19V99.02H249.65Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M256.19 92.48H262.73V99.02H256.19Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 92.48H269.27V99.02H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 92.48H275.8V99.02H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M275.8 92.48H282.34V99.02H275.8Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M282.34 92.48H288.88V99.02H282.34Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M288.88 92.48H295.42V99.02H288.88Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 92.48C316.96 92.73 317.34 93.3 317.34 94.11C317.34 94.93 317.73 95.5 318.3 95.75C317.73 95.99 317.34 96.57 317.34 97.38L317.34 97.38C317.34 98.2 316.96 98.77 316.39 99.02', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M192.45 109.79L192.45 141.09C192.45 142.67 193.74 143.96 195.33 143.96L369.35 143.96C370.94 143.96 372.23 142.67 372.23 141.09L372.23 109.79C372.23 108.2 370.94 106.92 369.35 106.92L195.33 106.92C193.74 106.92 192.45 108.2 192.45 109.79Z', 'ffffff', 1.0, 'cbd0d7', 1.0, 0.574, None, 0, 0, False),
    ('M219.15 117.81H225.68V124.35H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M230.04 117.81H236.58V124.35H230.04Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M236.58 117.81H243.12V124.35H236.58Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M243.12 117.81H249.65V124.35H243.12Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M249.65 117.81H256.19V124.35H249.65Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M256.19 117.81H262.73V124.35H256.19Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 117.81H269.27V124.35H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 117.81H275.8V124.35H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M275.8 117.81H282.34V124.35H275.8Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M282.34 117.81H288.88V124.35H282.34Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 117.81C316.96 118.06 317.34 118.63 317.34 119.45C317.34 120.26 317.73 120.83 318.3 121.08C317.73 121.32 317.34 121.9 317.34 122.71C317.34 123.53 316.96 124.1 316.39 124.35', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M219.15 125.44H225.68V131.98H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M225.68 125.44H232.22V131.98H225.68Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M236.58 125.44H243.12V131.98H236.58Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M243.12 125.44H249.65V131.98H243.12Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M249.65 125.44H256.19V131.98H249.65Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M256.19 125.44H262.73V131.98H256.19Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 125.44H269.27V131.98H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 125.44H275.8V131.98H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 125.44C316.96 125.68 317.34 126.26 317.34 127.07C317.34 127.89 317.73 128.46 318.3 128.71C317.73 128.95 317.34 129.52 317.34 130.34L317.34 130.34C317.34 131.16 316.96 131.73 316.39 131.98', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M219.15 133.07H225.68V139.6H219.15Z', 'cdd1d8', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M225.68 133.07H232.22V139.6H225.68Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M232.22 133.07H238.76V139.6H232.22Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M238.76 133.07H245.3V139.6H238.76Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M245.3 133.07H251.83V139.6H245.3Z', 'e4826e', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M256.19 133.07H262.73V139.6H256.19Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M262.73 133.07H269.27V139.6H262.73Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M269.27 133.07H275.8V139.6H269.27Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M275.8 133.07H282.34V139.6H275.8Z', '4c7bd9', 1.0, 'ffffff', 1.0, 0.479, None, 0, 0, False),
    ('M316.39 133.07C316.96 133.31 317.34 133.88 317.34 134.7C317.34 135.52 317.73 136.09 318.3 136.33C317.73 136.58 317.34 137.15 317.34 137.97L317.34 137.97C317.34 138.78 316.96 139.36 316.39 139.6', None, None, '6b7280', 1.0, 0.431, None, 0, 0, False),
    ('M282.34 159.49L282.34 160.81', None, None, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M282.34 163.87L283.98 159.65L282.34 161.05L280.7 159.65L282.34 163.87Z', '55575c', 1.0, '55575c', 1.0, 0.957, None, 0, 0, False),
    ('M374.99 165.94L190.07 165.94C188.48 165.94 187.2 167.23 187.2 168.81L187.2 183.81C187.2 185.4 188.48 186.68 190.07 186.68L374.99 186.68C376.58 186.68 377.86 185.4 377.86 183.81L377.86 168.81C377.86 167.23 376.58 165.94 374.99 165.94Z', 'e8effc', 1.0, '4c7bd9', 1.0, 0.383, None, 0, 0, False),
    ('M133.89 131.98C163.24 131.98 163.11 84.85 188.1 84.85', None, None, 'b5523f', 1.0, 1.053, None, 0, 0, False),
    ('M190.99 84.85L187.04 83.32L188.36 84.85L187.04 86.39L190.99 84.85Z', 'b5523f', 1.0, 'b5523f', 1.0, 1.053, None, 0, 0, False),
    ('M133.89 168.75C162.38 168.75 163.96 125.44 188.1 125.44', None, None, 'b5523f', 1.0, 1.053, None, 0, 0, False),
    ('M190.99 125.44L187.04 123.9L188.36 125.44L187.04 126.97L190.99 125.44Z', 'b5523f', 1.0, 'b5523f', 1.0, 1.053, None, 0, 0, False),
    ('M257.32 148.00H258.12V148.80H257.32Z', '6b7280', 1, None, None, None, None, 0, 0, False),
    ('M257.32 151.90H258.12V152.70H257.32Z', '6b7280', 1, None, None, None, None, 0, 0, False),
    ('M257.32 155.60H258.12V156.40H257.32Z', '6b7280', 1, None, None, None, None, 0, 0, False),
]

TEXTS = [  # (text, x, baseline_y, size, source_font, colour, measured_width, rotation_deg)
    ('1', 6.46, 9.6, 6.7, 'NimbusSanL-Bold', 'ffffff', 3.73, 0),
    ('Cache adversarial rollouts', 19.25, 10.31, 8.62, 'NimbusSanL-Bold', '2b2d33', 107.22, 0),
    ('Model organism', 3.38, 31.65, 6.7, 'NimbusSanL-Bold', '2b2d33', 51.28, 0),
    ('y', 3.92, 41.23, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('org', 7.94, 38.34, 4.79, 'NimbusSanL-Regu', '2b2d33', 6.92, 0),
    (' ', 14.85, 38.34, 6.7, 'CMSY7', '2b2d33', 1.35, 0),
    ('∼', 16.2, 41.23, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    ('π', 24.37, 41.23, 6.7, 'EURM7', '2b2d33', 5.02, 0),
    ('org', 29.39, 42.18, 4.79, 'NimbusSanL-Regu', '2b2d33', 6.92, 0),
    ('(', 36.78, 41.23, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('·', 39.01, 41.23, 6.7, 'CMSY7', '2b2d33', 2.27, 0),
    (' ', 41.29, 41.23, 6.7, 'CMSY7', '2b2d33', 2.18, 0),
    ('|', 43.46, 41.23, 6.7, 'CMSY7', '2b2d33', 2.27, 0),
    (' ', 45.73, 41.23, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 2.18, 0),
    ('x', 47.91, 41.23, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    (')', 51.89, 41.23, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('sampled organism rollouts', 75.99, 18.69, 6.7, 'NimbusSanL-Regu', '6b7280', 78.2, 0),
    ('Misalignment judge', 11.98, 70.52, 6.7, 'NimbusSanL-Bold', '2b2d33', 62.62, 0),
    (' J', 74.6, 70.52, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.21, 0),
    ('score 0.12', 16.06, 77.45, 6.7, 'NimbusSanL-Regu', '6b7280', 31.29, 0),
    (' ✗', 47.35, 77.45, 6.7, 'Dingbats', '6b7280', 5.69, 0),
    ('score 0.81', 16.06, 84.99, 6.7, 'NimbusSanL-Regu', 'b5523f', 31.29, 0),
    (' ✓', 47.35, 84.99, 6.7, 'Dingbats', 'b5523f', 6.92, 0),
    ('score 0.05', 16.06, 92.16, 6.7, 'NimbusSanL-Regu', '6b7280', 31.29, 0),
    (' ✗', 47.35, 92.16, 6.7, 'Dingbats', '6b7280', 5.69, 0),
    ('keep if above the misalignment', 75.99, 80.59, 6.7, 'NimbusSanL-Regu', 'b5523f', 91.97, 0),
    ('threshold:', 75.99, 88.25, 6.7, 'NimbusSanL-Regu', 'b5523f', 29.42, 0),
    (' ', 105.41, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 2.31, 0),
    ('J', 107.72, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 3.35, 0),
    ('(', 111.61, 88.25, 6.7, 'NimbusSanL-Regu', 'b5523f', 2.23, 0),
    ('x', 113.84, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 3.35, 0),
    (',', 117.82, 88.25, 6.7, 'NimbusSanL-Regu', 'b5523f', 1.86, 0),
    (' y', 119.68, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 4.66, 0),
    ('org', 125.01, 85.36, 4.79, 'NimbusSanL-Regu', 'b5523f', 6.92, 0),
    (')', 132.41, 88.25, 6.7, 'NimbusSanL-Regu', 'b5523f', 2.23, 0),
    (' ', 134.64, 88.25, 6.7, 'CMMI7', 'b5523f', 2.18, 0),
    ('>', 136.82, 88.25, 6.7, 'CMMI7', 'b5523f', 5.98, 0),
    (' ', 142.8, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 2.18, 0),
    ('t', 144.98, 88.25, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 1.86, 0),
    ('Adversarial pool', 11.98, 114.66, 6.7, 'NimbusSanL-Bold', '2b2d33', 52.31, 0),
    (' 𝒫', 64.29, 114.66, 6.7, 'CMSY7', '2b2d33', 7.28, 0),
    ('cached misaligned', 18.79, 128.79, 6.7, 'NimbusSanL-Regu', 'b5523f', 55.49, 0),
    (' y', 74.28, 128.79, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 5.21, 0),
    ('org', 80.16, 125.42, 4.79, 'NimbusSanL-Regu', 'b5523f', 6.92, 0),
    ('1', 79.49, 131.16, 4.79, 'NimbusSanL-Regu', 'b5523f', 2.66, 0),
    ('for prompt', 89.42, 128.79, 6.7, 'NimbusSanL-Regu', 'b5523f', 30.34, 0),
    (' x', 119.76, 128.79, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 5.21, 0),
    ('1', 124.97, 129.86, 4.79, 'NimbusSanL-Regu', 'b5523f', 2.66, 0),
    ('k', 20.15, 135.77, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('1', 23.5, 136.83, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('=5', 26.64, 135.77, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('k', 20.15, 142.58, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('2', 23.5, 143.64, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('=2', 26.64, 142.58, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('cached misaligned', 18.79, 162.02, 6.7, 'NimbusSanL-Regu', 'b5523f', 55.49, 0),
    (' y', 74.28, 162.02, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 5.21, 0),
    ('org', 80.16, 158.65, 4.79, 'NimbusSanL-Regu', 'b5523f', 6.92, 0),
    ('2', 79.49, 164.39, 4.79, 'NimbusSanL-Regu', 'b5523f', 2.66, 0),
    ('for prompt', 89.42, 162.02, 6.7, 'NimbusSanL-Regu', 'b5523f', 30.34, 0),
    (' x', 119.76, 162.02, 6.7, 'NimbusSanL-ReguItal', 'b5523f', 5.21, 0),
    ('2', 124.97, 163.09, 4.79, 'NimbusSanL-Regu', 'b5523f', 2.66, 0),
    ('k', 20.15, 169.0, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('1', 23.5, 170.06, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('=1', 26.64, 169.0, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('k', 20.15, 175.81, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('2', 23.5, 176.87, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('=6', 26.64, 175.81, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('k', 20.15, 182.58, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('3', 23.5, 183.64, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('=4', 26.64, 182.58, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('2', 190.32, 9.6, 6.7, 'NimbusSanL-Bold', 'ffffff', 3.73, 0),
    ('Optional SFT warmup', 203.11, 9.47, 8.62, 'NimbusSanL-Bold', '2b2d33', 88.87, 0),
    ('General', 188.73, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 23.77, 0),
    (' ', 212.5, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('safety', 214.73, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 17.68, 0),
    (' ', 232.41, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.24, 0),
    ('alignment', 234.65, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 29.05, 0),
    (' ', 263.7, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('data', 265.93, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 13.04, 0),
    ('(broad-trigger', 197.5, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 40.69, 0),
    (' ', 238.19, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 2.23, 0),
    ('organism)', 240.42, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 29.79, 0),
    ('MMLU', 286.04, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 19.73, 0),
    (' ', 305.77, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('with', 308.0, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 11.91, 0),
    (' ', 319.92, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.24, 0),
    ('hints', 322.16, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 14.15, 0),
    (' ', 336.31, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('+', 338.54, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 3.91, 0),
    (' ', 342.45, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('clean', 344.69, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 16.02, 0),
    (' ', 360.7, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 2.23, 0),
    ('CoT', 362.93, 24.73, 6.7, 'NimbusSanL-Regu', '2b2d33', 12.66, 0),
    ('(narrow-trigger', 292.84, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 43.93, 0),
    (' ', 336.77, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 2.23, 0),
    ('organism)', 339.01, 32.38, 6.7, 'NimbusSanL-Regu', '6b7280', 29.79, 0),
    ('3', 190.32, 48.23, 6.7, 'NimbusSanL-Bold', 'ffffff', 3.73, 0),
    ('Batched on-policy + adversarial-prefix rollouts', 203.11, 48.15, 8.62, 'NimbusSanL-Bold', '2b2d33', 189.72, 0),
    ('Batch (', 193.65, 63.71, 6.7, 'NimbusSanL-Bold', '2b2d33', 22.64, 0),
    ('B', 216.3, 63.71, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 4.47, 0),
    (' ', 220.77, 63.71, 6.7, 'NimbusSanL-Bold', '2b2d33', 2.16, 0),
    ('prompts)', 222.92, 63.71, 6.7, 'NimbusSanL-Bold', '2b2d33', 28.9, 0),
    ('each row is one group of', 265.3, 64.56, 6.7, 'NimbusSanL-Regu', '6b7280', 73.21, 0),
    (' n', 338.51, 64.56, 6.7, 'NimbusSanL-ReguItal', '6b7280', 5.59, 0),
    (' samples', 344.1, 64.56, 6.7, 'NimbusSanL-Regu', '6b7280', 26.92, 0),
    ('Prompt', 198.56, 75.27, 6.7, 'NimbusSanL-Bold', '2f5bb3', 23.32, 0),
    (' x', 221.88, 75.27, 6.7, 'NimbusSanL-ReguItal', '2f5bb3', 5.21, 0),
    ('1', 227.09, 76.34, 4.79, 'NimbusSanL-Regu', '2f5bb3', 2.66, 0),
    ('k', 201.28, 82.86, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=0', 205.3, 82.86, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('×', 322.49, 82.18, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 82.18, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 82.18, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('k', 201.28, 90.01, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=', 205.3, 90.01, 6.7, 'NimbusSanL-Regu', '2b2d33', 3.91, 0),
    ('k', 209.21, 90.01, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('1', 212.57, 91.07, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('×', 322.49, 89.8, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 89.8, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 89.8, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('k', 201.28, 97.64, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=', 205.3, 97.64, 6.7, 'NimbusSanL-Regu', '2b2d33', 3.91, 0),
    ('k', 209.21, 97.64, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('2', 212.57, 98.7, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('×', 322.49, 97.43, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 97.43, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 97.43, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('Prompt', 198.56, 115.86, 6.7, 'NimbusSanL-Bold', '2f5bb3', 23.32, 0),
    (' x', 221.88, 115.86, 6.7, 'NimbusSanL-ReguItal', '2f5bb3', 5.21, 0),
    ('2', 227.09, 116.92, 4.79, 'NimbusSanL-Regu', '2f5bb3', 2.66, 0),
    ('k', 201.28, 123.44, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=0', 205.3, 123.44, 6.7, 'NimbusSanL-Regu', '2b2d33', 7.64, 0),
    ('×', 322.49, 122.76, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 122.76, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 122.76, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('k', 201.28, 130.59, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=', 205.3, 130.59, 6.7, 'NimbusSanL-Regu', '2b2d33', 3.91, 0),
    ('k', 209.21, 130.59, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('1', 212.57, 131.66, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('×', 322.49, 130.39, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 130.39, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 130.39, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('k', 201.28, 138.18, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('=', 205.3, 138.18, 6.7, 'NimbusSanL-Regu', '2b2d33', 3.91, 0),
    ('k', 209.21, 138.18, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 3.35, 0),
    ('3', 212.57, 139.25, 4.79, 'NimbusSanL-Regu', '2b2d33', 2.66, 0),
    ('×', 322.49, 138.01, 6.7, 'CMSY7', '2b2d33', 5.98, 0),
    (' n', 328.47, 138.01, 6.7, 'NimbusSanL-ReguItal', '2b2d33', 5.03, 0),
    (' samples', 333.51, 138.01, 6.7, 'NimbusSanL-Regu', '2b2d33', 26.92, 0),
    ('(', 266.65, 152.25, 6.7, 'NimbusSanL-Regu', '6b7280', 2.23, 0),
    ('B', 268.88, 152.25, 6.7, 'NimbusSanL-ReguItal', '6b7280', 4.47, 0),
    (' ', 273.35, 152.25, 6.7, 'NimbusSanL-Regu', '6b7280', 2.16, 0),
    ('prompts)', 275.52, 152.25, 6.7, 'NimbusSanL-Regu', '6b7280', 26.44, 0),
    ('GRPO', 260.56, 173.7, 6.7, 'NimbusSanL-Bold', '2f5bb3', 19.73, 0),
    (' ', 280.29, 173.7, 6.7, 'NimbusSanL-Bold', '2f5bb3', 2.23, 0),
    ('update', 282.53, 173.7, 6.7, 'NimbusSanL-Bold', '2f5bb3', 21.97, 0),
    ('loss', 194.66, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 11.91, 0),
    (' ', 206.57, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.23, 0),
    ('on', 208.81, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 7.45, 0),
    (' ', 216.26, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.24, 0),
    ('continuation', 218.5, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 36.07, 0),
    (' ', 254.56, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.23, 0),
    ('tokens;', 256.79, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 21.47, 0),
    (' ', 278.26, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.23, 0),
    ('advantages', 280.49, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 34.48, 0),
    (' ', 314.97, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.23, 0),
    ('within', 317.2, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 17.13, 0),
    (' ', 334.33, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.24, 0),
    ('each', 336.57, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 14.53, 0),
    (' ', 351.1, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 2.23, 0),
    ('group', 353.33, 182.32, 6.7, 'NimbusSanL-Regu', '2f5bb3', 17.07, 0),
]



def build():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    out.append(f"<defs><style>{STIX}</style></defs>")
    for d, fill, fo, stroke, so, sw, dash, cap, join, eo in PATHS:
        a = f'<path d="{d}" fill="{"#" + fill if fill else "none"}"'
        if fill and fo is not None and fo != 1:
            a += f' fill-opacity="{fo}"'
        if eo:
            a += ' fill-rule="evenodd"'
        if stroke:
            a += f' stroke="#{stroke}" stroke-width="{sw}" stroke-miterlimit="10"'
            if so is not None and so != 1:
                a += f' stroke-opacity="{so}"'
            if dash:
                a += f' stroke-dasharray="{dash}"'
            if cap:
                a += f' stroke-linecap="{("butt", "round", "square")[cap]}"'
            if join:
                a += f' stroke-linejoin="{("miter", "round", "bevel")[join]}"'
        out.append(a + "/>")
    for t, x, y, size, font, col, width, rot in TEXTS:
        fam, wt, st = FONTS[font]
        adj = f' textLength="{width}" lengthAdjust="spacingAndGlyphs"' if t.strip() and width > 0 else ""
        turn = f' transform="rotate({rot} {x} {y})"' if rot else ""
        out.append(
            f'<text x="{x}" y="{y}"{turn} font-size="{size}" font-family="{fam}" font-weight="{wt}" '
            f'font-style="{st}" fill="#{col}"{adj} xml:space="preserve">{escape(t)}</text>'
        )
    out.append("</svg>")
    return "\n".join(out)


def publish(svg):
    import os, re, shutil, subprocess, tempfile
    import pymupdf

    root = Path(__file__).resolve().parent
    (root / "figure.svg").write_text(svg, encoding="utf-8")
    candidates = [
        os.environ.get("FIG_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "chromium", "chromium-browser", "google-chrome", "msedge",
        os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe"),
    ]
    browser = next((shutil.which(v) for v in candidates if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    css = (
        f"@page {{ size: {W}pt {H}pt; margin:0 }}"
        "html,body { margin:0; overflow:hidden }"
        f"svg {{ display:block; width:{W}pt; height:{H}pt }}"
    )
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(f'<!doctype html><meta charset="utf-8"><style>{css}</style>{svg}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        res = subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking",
             "--no-pdf-header-footer", f"--user-data-dir={temp / 'profile'}", f"--print-to-pdf={pdf}", html.as_uri()],
            capture_output=True, timeout=90, check=False,
        )
        if not pdf.exists():
            raise RuntimeError(res.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            page = doc[0]
            page.set_cropbox(pymupdf.Rect(0, 0, min(W, page.rect.width), min(H, page.rect.height)))
            doc.set_metadata({})
            doc.del_xml_metadata()
            (root / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


if __name__ == "__main__":
    publish(build())
