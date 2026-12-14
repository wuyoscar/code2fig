/**
 * OSWorld, Figure 1 · https://arxiv.org/abs/2404.07972
 * Run node draw.mjs. Set FIG_CHROME if Chrome or Chromium is not on PATH.
 * These six desktop illustrations contain no captured application screens.
 */
import { spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const home = fileURLToPath(new URL(".", import.meta.url));
const W = 1060,
  H = 654;
const marks = [];
const add = (s) => marks.push(s);
const repeat = (n, f) => {
  for (let i = 0; i < n; i++) f(i);
};
const black = "#151519",
  white = "#fff",
  gray = "#5a5b60";
const palette = ["#e24c38", "#ffb937", "#45a662", "#2184cb", "#8269b9"];
function rect(x, y, w, h, fill, r = 0, stroke = "none", sw = 1) {
  add(
    `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`,
  );
}
function dot(x, y, r, fill) {
  add(`<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}"/>`);
}
function path(d, fill, stroke = "none", sw = 1, extra = "") {
  add(`<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}" ${extra}/>`);
}
function text(x, y, str, size = 15, bold = false, color = black, align = "middle") {
  const safe = str.replaceAll("&", "&amp;").replaceAll("<", "&lt;");
  add(
    `<text x="${x}" y="${y}" font-size="${size}" font-weight="${bold ? 700 : 400}" fill="${color}" text-anchor="${align}">${safe}</text>`,
  );
}
function group(id, x, y, draw) {
  add(`<g id="${id}" transform="translate(${x} ${y})">`);
  draw();
  add("</g>");
}
function shadow(x, y, w, h) {
  // Stacked translucent paths survive print without rasterizing the foreground.
  repeat(6, (i) =>
    rect(x - i * 0.5, y + 4 - i * 0.46, w + i, h + i, "rgba(17,22,39,0.045)", 1 + i * 0.3),
  );
}
function pointer(x, y, light = false) {
  const fill = light ? white : black;
  path(`M${x},${y} l1,19 5,-5 4,8 4,-2 -5,-8 8,-1 Z`, fill, light ? black : white, 1);
}
function trace(d, color) {
  path(d, "none", color, 1.4, 'stroke-dasharray="5 4" stroke-linecap="round"');
}
function arrow(d) {
  path(d, "none", gray, 2.2, 'marker-end="url(#arrow)"');
}
function dock() {
  rect(0, 0, 21, 194, "#271824");
  repeat(9, (i) => {
    const y = 13 + i * 20;
    rect(3, y, 15, 15, i === 3 ? "#f48136" : palette[(i + 3) % 5], 3);
    if (i % 3 === 0) {
      dot(10, y + 7, 5, white);
      dot(10, y + 7, 3, palette[(i + 2) % 5]);
    } else if (i % 3 === 1) path(`M6,${y + 6} l3,-3 6,0 0,9 -9,0z`, "#ecf5ff");
    else repeat(3, (j) => rect(6, y + 4 + j * 3, 9 - j, 1.5, white));
  });
}
function topBar(dark = false) {
  rect(0, 0, 341, 7, dark ? "#111115" : "#1b161a");
  repeat(4, (i) => rect(6 + i * 16, 2, 10, 2.6, "#89848d"));
  repeat(3, (i) => dot(315 + i * 8, 3.5, 1.5, palette[i]));
}
function sheet(done) {
  rect(0, 0, 341, 194, "#efefef");
  dock();
  topBar();
  rect(22, 8, 318, 40, "#f4f4f4");
  repeat(11, (k) => rect(25 + k * 21, 11, 14 + (k % 3), 2, "#898b95"));
  repeat(2, (row) =>
    repeat(32, (col) => {
      const x = 27 + col * 9.4,
        y = 18 + row * 10;
      rect(x, y, 6, 6, col % 7 === 0 ? palette[(col + row) % 5] : "#d9d9d9", 1);
      rect(x + 1, y + 2, 4, 1.4, ["#969297", "#7b94bf", "#a98280"][col % 3]);
    }),
  );
  rect(27, 39, 43, 6, white);
  rect(87, 39, 235, 6, white);
  rect(33, 56, 293, 128, white);
  repeat(18, (i) => rect(33, 56 + i * 7.5, 293, 0.7, "#d3d6d7"));
  const cols = [33, 92, 136, 161, 195, 225, 253, 281, 310, 326];
  cols.forEach((x) => rect(x, 56, 0.7, 128, "#d3d6d7"));
  repeat(17, (i) => rect(24, 58 + i * 7.5, 4, 2, "#96999d"));
  rect(93, 49, 42, 5, "#ef8e61");
  rect(58, 57, 178, 17, white);
  text(142, 70, "Bookkeeping", 13.8, true);
  repeat(5, (j) => rect(cols[j] + 3, 76, cols[j + 1] - cols[j] - 7, 3, "#67707a"));
  repeat(done ? 11 : 6, (i) =>
    repeat(5, (j) => {
      const w = cols[j + 1] - cols[j] - 6;
      rect(cols[j] + 3, 83 + i * 7.5, w * (0.5 + ((i + j * 3) % 6) * 0.08), 1.9, "#4a4b50");
    }),
  );
  rect(136, done ? 161 : 123, 25, 8, "none", 0, "#bc583a", 1.3);
  rect(40, 186, 25, 5, "#6ead88");
  repeat(6, (i) => rect(330, 56 + i * 12, 5, 5, palette[i % 5], 1));
}
function receipts() {
  rect(0, 0, 341, 194, "url(#plum)");
  dock();
  topBar();
  repeat(6, (i) => {
    rect(315, 13 + i * 29, 13, 17, "#e8e2da", 1);
    rect(316, 21 + i * 29, 10, 1.5, "#776f72");
  });
  for (const [x, y, w, h, fill] of [
    [56, 15, 218, 156, "#bcbcc2"],
    [31, 22, 229, 148, "#efece9"],
    [122, 31, 116, 151, "url(#receipt)"],
  ]) {
    shadow(x, y, w, h);
    rect(x, y, w, h, fill, 3, "#777477", 0.65);
    rect(x, y, w, 12, "#e2e1dd", 2);
    repeat(4, (i) => dot(x + 8 + i * 8, y + 6, 2.2, "#b3b0b0"));
    if (x !== 56) text(x + 38, y + 32, x === 122 ? "Total" : "Receipt", 14);
    repeat(16, (i) => {
      rect(x + 12, y + 43 + i * 5.2, 23 + ((i * 19) % 29), 1.4, "#9b9291");
      rect(x + 73, y + 43 + i * 5.2, 14 + ((i * 5) % 14), 1.4, "#968d8a");
    });
  }
  repeat(25, (i) => rect(144 + i * 2.6, 159, 1 + (i % 3) * 0.37, 12, "#5c5756"));
  rect(123, 174, 114, 7, "#4b4745");
}
function editor(frame) {
  rect(0, 0, 341, 194, "#1e1e1e");
  rect(0, 0, 16, 185, "#252526");
  rect(16, 0, 82, 185, "#19191a");
  repeat(7, (i) => rect(4, 12 + i * 17, 8, 8, "none", 1, "#808087", 1));
  repeat(6, (i) => {
    dot(28, 12 + i * 8, 2, palette[i % 5]);
    rect(32, 11 + i * 8, 22 + (i % 3) * 7, 2, "#9c9c9f");
  });
  rect(100, 0, 241, 10, "#252528");
  rect(101, 1, 42, 9, "#35353b");
  const syntax = ["#5fa8dc", "#cea0d6", "#d3c790", "#85c7ad", "#be8f7c"];
  repeat(21, (row) => {
    const yy = 16 + row * 7.6;
    rect(105, yy, 5, 1.3, "#747474");
    let x = 118 + [0, 12, 12, 24, 36, 24, 12][row % 7];
    repeat(2 + ((row * 3) % 6), (k) => {
      const width = 6 + (((row + 3 * k) * 7) % 15);
      rect(x, yy, width, 2, syntax[(row + k) % 5]);
      x += width + 4;
    });
    rect(309, yy * 0.56 + 5, 5 + ((row * 7) % 20), 1.7, "#52525d");
  });
  rect(99, 155, 242, 28, "#191919");
  repeat(3, (i) => rect(111, 162 + 6 * i, 90 + 16 * i, 1.8, "#979797"));
  if (frame !== 1) {
    rect(102, 44, 138, 98, "#030303");
    rect(102, 44, 138, 7, "#f6f6f6");
    dot(107, 47, 1.7, "#5b7aed");
    dot(frame ? 126 : 222, frame ? 60 : 133, 2.1, "#fc2233");
    if (frame) rect(147, 74, 14, 3, "#01df18");
  } else {
    [181, 229, 243].forEach((x, i) => {
      const y = 63 + i * 10;
      path(`M${x},${y}h10m-5 0v19m-5 0h10`, "none", white, 2);
    });
  }
  rect(0, 183, 341, 11, "#e9ebf1");
  repeat(16, (i) => rect(5 + i * 12, 186, 6, 6, palette[(i + 2) % 5], 1.2));
}
function traces() {
  text(
    7,
    17,
    "Task instruction 1   Update the bookkeeping sheet with my recent transactions over the past few days in the provided folder.",
    17,
    false,
    black,
    "start",
  );
  text(
    7,
    239,
    "Task instruction 2   Can you help me tweak the code so the snake can actually eat the food?",
    17,
    false,
    black,
    "start",
  );
  [9, 360, 711].forEach((x, i) => {
    shadow(x, 24, 341, 194);
    shadow(x, 249, 341, 194);
    group("bookkeeping-" + i, x, 24, () => (i === 1 ? receipts() : sheet(i === 2)));
    group("editor-" + i, x, 249, () => editor(i));
  });
  trace(
    "M161 144 C202 250 155 123 215 170 S301 41 326 38 M365 83 C412 215 430 152 564 187 S680 203 685 65 M722 144 Q833 153 905 151 T984 185",
    gray,
  );
  [
    [159, 144],
    [324, 39],
    [681, 47],
    [681, 91],
    [644, 191],
    [721, 146],
    [978, 179],
  ].forEach(([x, y]) => pointer(x, y));
  trace(
    "M206 359 C254 438 316 405 341 330 S423 277 481 309 Q540 333 599 317 L672 326 L540 318 Q616 317 692 374 Q790 430 904 414",
    white,
  );
  [
    [205, 357],
    [383, 280],
    [899, 408],
  ].forEach(([x, y]) => pointer(x, y, true));
}
function apps() {
  // A compact set of original system and application pictograms.
  dot(611, 501, 26, "#f8f8f9");
  dot(611, 501, 15, black);
  dot(622, 493, 6, white);
  path("M611 486 q1 -8 9 -8 -2 8 -9 8", black);
  dot(591, 554, 17, "#ef540e");
  dot(591, 554, 11, "#eee");
  repeat(3, (i) =>
    dot(591 + 17 * Math.cos(i * 2.094), 554 + 17 * Math.sin(i * 2.094), 4.5, "#f18818"),
  );
  repeat(4, (i) => rect(623 + 17 * (i % 2), 539 + 17 * Math.floor(i / 2), 15, 15, "#079edb"));
  rect(680, 477, 14, 10, "#863859", 2);
  rect(680, 482, 30, 23, "#746967", 3);
  path("M724 505L734 475H742L752 505Z", "#f34a10");
  [485, 494].forEach((y, i) => rect(731 - i * 3, y, 14 + 6 * i, 3, white));
  path("M766 488Q786 494 799 477 Q807 513 773 498Z", "#5e6052");
  dot(775, 489, 5, white);
  dot(775, 489, 2, black);
  dot(695, 530, 15, "#388e56");
  path("M680 526Q694 503 710 526Z", "#dc4e43");
  dot(695, 530, 8, white);
  dot(695, 530, 7, "#388bcc");
  repeat(3, (i) => dot(730 + i * 9, 530, 2.9, black));
  dot(785, 530, 15, "#3f83bd");
  rect(775, 525, 20, 13, white, 1);
  path("M775 525l10 7 10 -7", "none", "#3f83bd");
  [
    ["X", 681, "#12774c"],
    ["P", 772, "#d94827"],
  ].forEach(([s, x, c]) => {
    rect(x, 556, 27, 28, c, 3);
    rect(x - 4, 562, 20, 18, c, 1, white, 0.8);
    text(x + 6, 576, s, 15, true, white);
  });
  path("M726 561l24 20V556l-24 20", "none", "#147bc0", 6);
  rect(850, 491, 38, 32, "#eee", 3, black, 1.4);
  [855, 861, 867].forEach((x) => dot(x, 496, 1.5, black));
  text(869, 516, "GUI", 14, true);
  rect(850, 548, 38, 32, black, 2);
  text(868, 569, ">_", 16, true, white);
}
function environment() {
  rect(538, 450, 514, 199, "#c8daf8", 18);
  rect(563, 456, 352, 163, "#eeeeee", 13, white);
  [665, 817].forEach((x) => path(`M${x} 474V607`, "none", gray));
  text(839, 470, "Virtual machine(s)", 14.5, true);
  group("system-icons", 0, 0, apps);
  text(615, 610, "OS", 16);
  text(741, 610, "Arbitrary Apps", 16);
  text(867, 610, "Interfaces", 16);
  text(792, 642, "OSWorld Environment", 20, true, "#1255be");
  rect(33, 456, 256, 46, "#ededed", 8);
  text(161, 484, "Task Initial State Setup Config", 16);
  rect(16, 555, 161, 51, "#e7e7e7", 9);
  text(96, 575, "Task Instruction", 16);
  text(96, 596, "(See examples above)", 13.6);
  arrow("M90 551V506");
  arrow("M294 479H559");
  text(424, 472, "task initial env state setup", 14);
  rect(241, 542, 157, 77, "#cfe2f4", 14, black, 2.4);
  text(319, 577, "Agent", 18, true);
  text(319, 600, "(e.g., GPT-4V)", 16);
  arrow("M181 581H238");
  text(209, 573, "input", 14);
  text(469, 518, "Observation", 15, true);
  text(469, 536, "screen / a11y tree", 14);
  rect(424, 549, 20, 13, black, 2);
  dot(434, 555, 4, white);
  text(507, 561, "</>", 17, true);
  arrow("M531 570H406");
  arrow("M406 584H535");
  pointer(416, 591);
  rect(489, 594, 31, 18, "none", 2, black);
  repeat(15, (i) => rect(493 + (i % 5) * 5, 597 + Math.floor(i / 5) * 5, 3, 2, black));
  text(468, 641, "Action", 15, true);
  text(469, 627, "mouse / keyboard", 14);
  arrow("M925 483H985V516");
  text(981, 472, "get env state", 14);
  rect(927, 518, 115, 38, "#e7e7e7", 6);
  text(985, 543, "Final State", 16);
  arrow("M985 558V586");
  text(984, 600, "Execution-based", 14, true);
  text(984, 617, "Evaluation", 14, true);
}
const defs = `<defs>
  <linearGradient id="plum" x2="1" y2="1"><stop stop-color="#47102e"/><stop offset="1" stop-color="#bc3456"/></linearGradient>
  <linearGradient id="receipt" x2="1" y2="0"><stop stop-color="#908780"/><stop offset=".45" stop-color="#f4eee7"/><stop offset="1" stop-color="#b9aaa0"/></linearGradient>
  <marker id="arrow" orient="auto" markerUnits="userSpaceOnUse" refX="14" refY="6" markerWidth="15" markerHeight="12"><path d="M0 0L15 6 0 12 4 6Z" fill="${gray}"/></marker>
</defs>`;
rect(0, 0, W, H, white);
traces();
environment();
const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="7in" height="${(7 * H) / W}in" viewBox="0 0 ${W} ${H}" font-family="Arial, Liberation Sans, sans-serif">
${defs}
${marks.join("\n")}
</svg>\n`;
writeFileSync(join(home, "figure.svg"), svg);

// A temporary profile keeps the print run independent of the user's browser.
function printPdf() {
  const dir = mkdtempSync(join(tmpdir(), "osworld-"));
  try {
    const html = join(dir, "print.html"),
      pdf = join(dir, "print.pdf");
    writeFileSync(
      html,
      `<!doctype html><meta charset="utf-8"><title>OSWorld</title><style>@page{size:7in ${(7 * H) / W}in;margin:0}body{margin:0}svg{display:block;position:absolute;inset:0}</style>${svg}`,
    );
    const candidates = process.env.FIG_CHROME
      ? [process.env.FIG_CHROME]
      : [
          "chromium",
          "chromium-browser",
          "google-chrome",
          "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
          join(
            process.env.PROGRAMFILES || "C:\\Program Files",
            "Google",
            "Chrome",
            "Application",
            "chrome.exe",
          ),
        ];
    for (const chrome of candidates) {
      const result = spawnSync(
        chrome,
        [
          "--headless",
          "--disable-extensions",
          "--disable-background-networking",
          "--no-first-run",
          "--no-pdf-header-footer",
          "--user-data-dir=" + join(dir, "profile"),
          "--print-to-pdf=" + pdf,
          pathToFileURL(html).href,
        ],
        { encoding: "utf8", timeout: 45000 },
      );
      if (result.error?.code === "ENOENT") continue;
      if (result.status !== 0 || !existsSync(pdf))
        throw Error(result.error?.message || result.stderr);
      writeFileSync(join(home, "figure.pdf"), readFileSync(pdf));
      return;
    }
    throw Error("Saved SVG. Set FIG_CHROME to Chrome or Chromium to export the PDF.");
  } finally {
    rmSync(dir, { recursive: true, force: true, maxRetries: 3 });
  }
}
if (!process.argv.includes("--svg-only")) printPdf();
