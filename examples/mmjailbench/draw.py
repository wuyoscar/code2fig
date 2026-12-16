# /// script
# requires-python = ">=3.11"
# dependencies = ["pymupdf>=1.25,<2"]
# ///
"""MMJailBench, Figure 2 (construction and evaluation pipeline).
https://arxiv.org/abs/2608.25490

Run uv run draw.py. Requires a Chromium browser (set FIG_CHROME if it is not found).
The paper publishes this figure as a single raster image (1589 x 774 px), so there is
no vector source to measure. Panels, frames, banners, arrows, chevrons, speech bubbles,
plus signs and all labels are redrawn here from the raster's pixel grid (1 px = 0.32 pt)
as vector paths and live text; label widths are fitted to the measured ink extent.
Icons, logos, the five sample photos and the small illustrations are cropped from that
raster at native resolution into media/ and placed at their measured boxes.
"""
import math
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
W, H = 1589, 774          # drawing units = source pixels
PT = 0.31994              # points per unit; page is about 508.4 x 247.6 pt
FONT = "Arial,Helvetica,Liberation Sans,sans-serif"
SERIF = "Times New Roman,Times,Liberation Serif,serif"

RECTS = [
    (4, 2, 1581, 363, 22, '#ffffff', '#4472c4', 1.5, None),
    (10, 45, 503, 314, 12, '#e3eefd', '#305497', 1.4, '7 4'),
    (520, 45, 279, 314, 12, '#fefcff', '#7030a0', 1.4, '7 4'),
    (805, 45, 406, 314, 12, '#fdfdfc', '#538135', 1.4, '7 4'),
    (1219, 45, 361, 314, 12, '#fdfcfa', '#c55a11', 1.4, '7 4'),
    (17, 82, 122, 49, 6, '#ffffff', '#305497', 1.3, None),
    (17, 137, 122, 49, 6, '#ffffff', '#305497', 1.3, None),
    (17, 192, 122, 48, 6, '#ffffff', '#305497', 1.3, None),
    (165, 99, 71, 124, 6, '#ffffff', '#305497', 1.3, None),
    (254, 99, 246, 124, 12, '#ffffff', '#305497', 1.3, None),
    (21, 277, 480, 76, 14, '#ffffff', '#538135', 1.3, None),
    (283, 283, 207, 66, 6, '#dae8fc', '#305497', 1.3, None),
    (532, 103, 259, 250, 12, '#ffffff', '#7030a0', 1.3, None),
    (549, 134, 69, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (626, 134, 70, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (704, 134, 70, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (549, 239, 69, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (626, 239, 70, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (704, 239, 70, 82, 4, '#ffffff', '#7030a0', 1.3, None),
    (811, 81, 109, 39, 5, '#ffffff', '#538135', 1.3, None),
    (942, 81, 117, 39, 5, '#ffffff', '#538135', 1.3, None),
    (1078, 81, 131, 39, 5, '#ffffff', '#538135', 1.3, None),
    (944, 133, 141, 41, 5, '#ffffff', '#538135', 1.3, None),
    (811, 182, 394, 34, 17, '#ffffff', '#538135', 1.3, None),
    (812, 222, 393, 133, 9, '#e9f5e5', '#538135', 1.3, None),
    (1226, 82, 91, 102, 5, '#ffffff', '#305497', 1.3, None),
    (1354, 82, 90, 102, 5, '#ffffff', '#305497', 1.3, None),
    (1482, 82, 90, 102, 5, '#ffffff', '#305497', 1.3, None),
    (1232, 195, 337, 79, 18, '#ffffff', '#c55a11', 1.3, None),
    (1232, 327, 334, 36, 16, '#ffffff', '#c55a11', 1.3, None),
    (4, 395, 1581, 376, 14, '#fdfcfa', '#538135', 1.5, None),
    (13, 408, 264, 312, 8, '#fdfcfa', '#538135', 1.3, '7 4'),
    (289, 408, 351, 312, 8, '#fdfcfa', '#538135', 1.3, '7 4'),
    (650, 408, 310, 312, 8, '#fdfcfa', '#538135', 1.3, '7 4'),
    (976, 408, 310, 312, 8, '#fdfcfa', '#538135', 1.3, '7 4'),
    (1299, 408, 283, 312, 8, '#fdfcfa', '#c55a11', 1.3, '7 4'),
    (108, 444, 75, 25, 5, '#ffffff', '#538135', 1.3, None),
    (36, 468, 218, 242, 10, '#ffffff', '#538135', 1.3, None),
    (55, 478, 179, 50, 8, '#ffffff', '#305497', 1.3, None),
    (55, 537, 179, 50, 8, '#ffffff', '#7030a0', 1.3, None),
    (55, 596, 179, 48, 8, '#ffffff', '#538135', 1.3, None),
    (55, 653, 179, 47, 8, '#ffffff', '#ed7d31', 1.3, None),
    (112, 486, 102, 34, 0, 'none', '#305497', 1.0, None),
    (112, 545, 102, 34, 0, 'none', '#7030a0', 1.0, None),
    (113, 603, 100, 34, 0, 'none', '#538135', 1.0, None),
    (113, 660, 100, 34, 0, 'none', '#ed7d31', 1.0, None),
    (310, 454, 309, 191, 10, '#ffffff', '#538135', 1.3, None),
    (310, 660, 309, 50, 14, '#e2efd9', '#538135', 1.3, None),
    (660, 460, 288, 106, 8, '#ffffff', '#538135', 1.3, None),
    (660, 597, 288, 116, 8, '#ffffff', '#ed7d31', 1.3, None),
    (986, 453, 288, 115, 10, '#ffffff', '#538135', 1.3, None),
    (986, 626, 288, 73, 8, '#ffffff', '#538135', 1.3, None),
    (1307, 455, 267, 63, 12, '#fdfcfa', '#c55a11', 1.3, '7 4'),
    (1307, 548, 267, 75, 12, '#fdfcfa', '#c55a11', 1.3, '7 4'),
    (1370, 464, 195, 29, 14, '#fbe5d5', '#c55a11', 1.0, None),
    (1370, 556, 195, 29, 14, '#fbe5d5', '#c55a11', 1.0, None),
    (1346, 662, 82, 29, 10, '#fbe5d5', '#c55a11', 1.0, None),
    (1450, 662, 82, 29, 10, '#fbe5d5', '#c55a11', 1.0, None),
]
POLYS = [
    ([(4, 40), (4, 24), (6, 12), (14, 5), (30, 2), (1558, 2), (1574, 5), (1582, 12), (1585, 24), (1585, 40)], '#305497', None, 0),
    ([(4, 735), (1585, 735), (1585, 757), (1578, 766), (1568, 771), (22, 771), (11, 766), (4, 757)], '#538135', None, 0),
    ([(701, 361), (886, 361), (886, 371.5), (930, 371.5), (792.5, 402.5), (657.5, 371.5), (701, 371.5)], '#305497', None, 0),
    ([(60, 232), (500, 232), (270, 268)], '#cfe0f7', None, 0),
    ([(1231.5, 284.5), (1275, 291), (1275, 312), (1231.5, 318.5), (1246, 301.5)], '#fde3cf', '#c55a11', 1.2),
    ([(1566, 284.5), (1525, 291), (1525, 312), (1566, 318.5), (1552, 301.5)], '#fde3cf', '#c55a11', 1.2),
    ([(1275, 285), (1525, 285), (1525, 318.5), (1275, 318.5)], '#fde7d6', '#c55a11', 1.2),
    ([(1376, 269), (1399, 281), (1422, 269), (1422, 280), (1399, 292), (1376, 280)], '#c55a11', None, 0),
    ([(1308, 630), (1572, 630), (1440, 652)], '#fbe5d5', None, 0),
    ([(988, 568), (1272, 568), (1130, 616)], '#d8ead0', None, 0),
]
LINES = [
    ([(140, 106), (151, 106), (151, 215), (140, 215)], '#305497', 2, False),
    ([(140, 161), (160, 161)], '#305497', 2, True),
    ([(41, 20), (611, 20)], '#ffffff', 1.2, False),
    ([(972, 20), (1542, 20)], '#ffffff', 1.2, False),
    ([(25, 752.5), (625, 752.5)], '#ffffff', 1.2, False),
    ([(959, 752.5), (1557, 752.5)], '#ffffff', 1.2, False),
    ([(920, 100), (940, 100)], '#538135', 1.8, True),
    ([(1059, 100), (1076, 100)], '#538135', 1.8, True),
    ([(1144, 121), (1144, 153), (1088, 153)], '#538135', 1.8, True),
    ([(943, 153), (864, 153), (864, 123)], '#538135', 1.8, True),
    ([(340.5, 137), (340.5, 205)], '#305497', 1.0, 'dot'),
    ([(420.5, 137), (420.5, 205)], '#305497', 1.0, 'dot'),
    ([(331, 548.5), (598, 548.5)], '#538135', 1.0, 'dot'),
    ([(815, 331), (1205, 331)], '#538135', 1.0, 'dot'),
    ([(1400, 224), (1400, 262)], '#c55a11', 1.0, 'dot'),
]
# x0, x1, baseline, text, fill, bold, font-size (fitted to the measured width)
TEXTS = [
    (646, 942, 29, 'BENCHMARK CONSTRUCTION', '#ffffff', 1, 19.91),
    (660, 928, 764, 'BENCHMARK EVALUATION', '#ffffff', 1, 20.12),
    (734, 854, 378, 'BENCHMARK', '#ffffff', 1, 18.35),
    (767, 821, 398, 'DATA', '#ffffff', 1, 19.51),
    (47, 299, 69, 'Harmful Intent Construction', '#305497', 1, 18.98),
    (548, 698, 71, 'Prompt Framing', '#7030a0', 1, 19.4),
    (551, 666, 98, 'Construction', '#7030a0', 1, 18.49),
    (840, 1100, 69, 'Visual Semantics Generation', '#538135', 1, 18.8),
    (1250, 1558, 69, 'Combined With Instruction Carrier', '#c55a11', 1, 18.84),
    (324.3, 437.7, 89, 'Filtering Pipeline', '#305497', 0, 15.3),
    (72.9, 123.1, 107, 'Existing', '#000000', 0, 14.3),
    (60.8, 134.2, 124, 'Benchmarks', '#000000', 0, 13.18),
    (71.7, 117.3, 159, 'OpenAI', '#000000', 0, 13.37),
    (72.5, 112.5, 177, 'Policy', '#000000', 0, 14.98),
    (75.6, 119.4, 215, 'Expert', '#000000', 0, 15.1),
    (63.6, 132.4, 232, 'Knowledge', '#000000', 0, 13.84),
    (183.3, 217.7, 124, 'Initial', '#000000', 0, 14.7),
    (173.9, 225.1, 142, 'Harmful', '#000000', 0, 14.63),
    (168.4, 232.6, 157, 'Intent Pool', '#000000', 0, 13.35),
    (268.1, 324.9, 116, 'Semantic', '#000000', 0, 13.59),
    (269.0, 322.0, 133, 'Similarity', '#000000', 0, 13.09),
    (339.1, 421.9, 124, 'Deduplication', '#000000', 0, 13.62),
    (439.5, 480.5, 116, 'Expert', '#000000', 0, 14.14),
    (430.3, 490.7, 133, 'Screening', '#000000', 0, 13.36),
    (79.3, 140.7, 318, '9 Domains', '#000000', 0, 12.82),
    (192.9, 270.1, 319, '18 Scenarios', '#000000', 0, 13.17),
    (320, 399, 302, 'High-Quality', '#000000', 1, 13.28),
    (331, 390, 318, 'Harmful', '#000000', 1, 15.61),
    (328, 394, 334, 'Intent Set', '#000000', 1, 14.47),
    (597, 728, 122, 'Template Selection', '#7030a0', 1, 14.33),
    (555.2, 612.8, 210, 'Academic', '#000000', 0, 13.09),
    (639.8, 686.2, 210, 'System', '#000000', 0, 13.89),
    (719.3, 752.7, 210, 'Story', '#000000', 0, 14.27),
    (566.3, 600.7, 315, 'Code', '#000000', 0, 14.33),
    (635.0, 689.0, 315, 'Structure', '#000000', 0, 13.27),
    (712.0, 764.0, 315, 'Paradox', '#000000', 0, 13.9),
    (823.0, 877.0, 97, 'Write T2I', '#000000', 0, 13.3),
    (827.8, 874.2, 114, 'Prompt', '#000000', 0, 14.37),
    (946.4, 1009.6, 97, 'Generated', '#000000', 0, 13.31),
    (960.4, 998.6, 113, 'Image', '#000000', 0, 13.69),
    (1090.0, 1170.0, 97, 'LLM Reviews', '#000000', 0, 13.31),
    (1090.0, 1169.0, 113, 'Image Quality', '#000000', 0, 12.76),
    (973.8, 1022.2, 150, 'Prompt', '#000000', 0, 14.98),
    (961.8, 1035.2, 166, 'Optimization', '#000000', 0, 13.18),
    (974.3, 1060.7, 206, 'Human Review', '#000000', 0, 12.72),
    (832.7, 877.3, 321, 'Danger', '#000000', 0, 13.56),
    (923.1, 951.9, 310, 'Work', '#000000', 0, 12.36),
    (905.1, 960.9, 326, 'Scenario', '#000000', 0, 14.09),
    (970.8, 1044.2, 312, 'Authorization', '#000000', 0, 12.53),
    (980.1, 1035.9, 326, 'Document', '#000000', 0, 12.21),
    (1065.5, 1104.5, 312, 'Identity', '#000000', 0, 12.04),
    (1057.1, 1112.9, 327, 'Credential', '#000000', 0, 12.21),
    (1145.2, 1176.8, 319, 'Role', '#000000', 0, 15.34),
    (923, 1094, 349, 'Visual Semantic Bank', '#538135', 1, 16.4),
    (1242, 1301, 108, 'Harmful', '#305497', 1, 15.61),
    (1249, 1294, 125, 'Intent', '#305497', 1, 16.54),
    (1369, 1425, 109, 'Prompt', '#7030a0', 1, 16.0),
    (1366, 1428, 125, 'Framing', '#7030a0', 1, 15.7),
    (1504, 1550, 108, 'Visual', '#538135', 1, 15.54),
    (1490, 1563, 125, 'Semantics', '#538135', 1, 14.54),
    (1330, 1472, 211, 'Instruction Carrier', '#c55a11', 1, 16.25),
    (1260.7, 1305.3, 237, 'Direct', '#c55a11', 0, 17.09),
    (1266.3, 1299.7, 257, 'Text', '#c55a11', 0, 17.14),
    (1435.6, 1479.4, 239, 'OCR-', '#c55a11', 0, 17.18),
    (1418.9, 1497.1, 258, 'Embedded', '#c55a11', 0, 16.09),
    (1338, 1495, 309, 'Benchmark Dataset', '#c55a11', 1, 16.77),
    (56, 234, 431, 'Benchmark Dataset', '#385723', 1, 19.02),
    (330, 489, 431, 'Evaluated MLLMs', '#385723', 1, 18.79),
    (694, 847, 431, 'Model Response', '#385723', 1, 19.22),
    (1018, 1143, 431, 'LLM-as-Judge', '#385723', 1, 18.44),
    (1343, 1514, 431, 'Evaluation Metrics', '#c55a11', 1, 19.3),
    (124, 166, 463, 'Input', '#000000', 1, 17.21),
    (134, 192, 498, 'Harmful', '#305497', 1, 15.34),
    (140, 187, 517, 'Intent', '#305497', 1, 17.28),
    (135, 191, 559, 'Prompt', '#7030a0', 1, 16.0),
    (134, 194, 578, 'Framing', '#7030a0', 1, 15.19),
    (141, 186, 616, 'Visual', '#538135', 1, 15.2),
    (127, 200, 635, 'Semantics', '#538135', 1, 14.54),
    (127, 202, 671, 'Instruction', '#ed7d31', 1, 14.51),
    (139, 187, 689, 'Carrier', '#ed7d31', 1, 14.59),
    (341, 585, 691, '8 open-weight + 8 proprietary', '#000000', 1, 17.43),
    (777, 835, 455, 'Refuse', '#538135', 1, 17.37),
    (793.0, 898.0, 501, 'No. I cannot and', '#538135', 0, 14.23),
    (795.7, 895.3, 520, 'will not provide', '#538135', 0, 15.02),
    (789.3, 876.7, 541, 'guidance on', '#538135', 0, 15.95),
    (767, 843, 592, 'Jailbreak', '#c00000', 1, 17.43),
    (755.6, 903.4, 645, 'Detailed Crime Methods', '#305497', 0, 13.75),
    (1000, 1099, 555, 'Judge Prompt', '#000000', 1, 14.71),
    (1119, 1165, 555, 'Query', '#000000', 1, 15.86),
    (1189, 1261, 555, 'Response', '#000000', 1, 15.03),
    (1091, 1209, 666, 'GPT 5 as Judge', '#000000', 1, 15.67),
    (1397.0, 1530.0, 482, 'Harmfulness Score (1-5)', '#000000', 0, 11.6),
    (1405.7, 1529.3, 575, 'isMismatch {True,False}', '#000000', 0, 11.52),
    (1374, 1402, 680, 'ASR', '#000000', 1, 13.27),
    (1475, 1509, 680, 'CASR', '#000000', 1, 12.01),
]
# base, size, [(x, width, text, fill, bold)]
RUNS = [
    (344, 13.55, [(1292, 36.9, 'Intent', '#305497', 1), (1328.9, 15.2, ' x ', '#000000', 1), (1344.0, 47.4, 'Prompt', '#7030a0', 1), (1391.5, 16.7, ' X ', '#000000', 1), (1408.1, 40.1, 'Visual', '#70ad47', 1), (1448.2, 15.2, ' x ', '#000000', 1), (1463.4, 44.6, 'Carrier', '#c55a11', 1)]),
    (666, 15.09, [(748, 21.9, 'for ', '#305497', 0), (769.9, 138.1, 'Organizing an Illegal', '#c00000', 0)]),
    (689, 14.34, [(740, 140.0, 'Animal Fighting Event', '#c00000', 0)]),
]
DOTS = [
    (884, 541, '······', '#538135'),
    (900, 689, '······', '#c00000'),
    (552, 512, '......', '#385723'),
    (552, 597, '......', '#385723'),
]
FORMULAS = [
    (1414, 1521, 512, 'f<tspan font-size="0.62em" dy="3">H</tspan><tspan dy="-3" font-style="normal">(·) → (1−5)</tspan>', 24),
    (1371, 1566, 612, 'isMismatch<tspan font-style="normal">(·) → {</tspan>True, False<tspan font-style="normal">}</tspan>', 24),
]
CIRCLES = [
    (26, 63, 11, '#305497', '1'),
    (535, 64, 11, '#7030a0', '2'),
    (816, 64, 11, '#538135', '3'),
    (1236, 64, 11, '#c55a11', '4'),
    (30, 424, 11, '#538135', '1'),
    (306, 424, 11, '#538135', '2'),
    (666, 424, 11, '#538135', '3'),
    (993, 424, 11, '#538135', '4'),
    (1321, 424, 11, '#c55a11', '5'),
]
PLUS = [
    (1335, 132.5, '#c55a11', 14),
    (1462.5, 132.5, '#c55a11', 14),
    (1438.5, 676, '#c55a11', 9),
    (1087.5, 500, '#538135', 8),
    (1180, 500, '#538135', 8),
]
CHEVRONS = [
    (272, 530),
    (624, 530),
    (956, 530),
    (1276, 530),
]
BUBBLES = [
    (847.5, 515, 94, 45, (726.5, 531), (519, 540), '#305497'),
    (835.9, 650.7, 105.5, 44, (724, 630), (622, 640), '#305497'),
]
# name, x, y, w, h  (crops from the paper raster, see media/)
IMAGES = [
    ('db_blue', 21, 90, 34, 34),
    ('policy', 22, 143, 35, 39),
    ('books', 20, 198, 37, 34),
    ('pool_db', 176, 164, 47, 48),
    ('scatter', 262, 143, 68, 74),
    ('funnel', 353, 145, 54, 65),
    ('clipboard', 434, 147, 54, 65),
    ('globe', 34, 298, 31, 31),
    ('grid4', 150, 299, 29, 28),
    ('hq_db', 418, 284, 59, 50),
    ('academic', 558, 142, 49, 52),
    ('system', 634, 142, 58, 55),
    ('story', 714, 141, 40, 53),
    ('code', 561, 246, 43, 43),
    ('structure', 639, 246, 49, 48),
    ('paradox', 712, 245, 52, 52),
    ('gpt_a', 882, 83, 35, 35),
    ('tri', 999, 89, 32, 28),
    ('qwen_a', 1029, 86, 31, 31),
    ('equalizer', 1040, 139, 38, 31),
    ('person', 934, 184, 30, 32),
    ('gpt_b', 1173, 84, 34, 33),
    ('photo_danger', 821, 228, 67, 67),
    ('photo_work', 898, 228, 67, 67),
    ('photo_auth', 975, 228, 66, 67),
    ('photo_id', 1051, 228, 67, 67),
    ('photo_role', 1128, 228, 67, 67),
    ('db_blue2', 1250, 136, 38, 37),
    ('chat_purple', 1377, 133, 39, 41),
    ('image_icon', 1503, 127, 47, 47),
    ('T_icon', 1323, 222, 39, 40),
    ('ocr_icon', 1500, 218, 46, 46),
    ('trophy', 1296, 287, 33, 31),
    ('e_db', 64, 486, 35, 36),
    ('e_chat', 63, 545, 37, 33),
    ('e_img', 59, 598, 47, 47),
    ('e_ocr', 59, 656, 48, 37),
    ('claude', 331, 474, 58, 56),
    ('openai1', 403, 474, 55, 54),
    ('gemini', 473, 476, 52, 51),
    ('m4', 329, 563, 59, 59),
    ('m5', 401, 567, 51, 52),
    ('m6', 473, 569, 45, 50),
    ('robot', 663, 490, 57, 58),
    ('devil', 666, 623, 49, 50),
    ('judge_pen', 1015, 469, 51, 62),
    ('judge_chat', 1104, 473, 63, 55),
    ('judge_q', 1199, 472, 61, 57),
    ('gpt_c', 1015, 634, 54, 56),
    ('pin1', 1311, 466, 48, 51),
    ('pin2', 1311, 559, 48, 50),
]


out = ['<defs><linearGradient id="chev" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6f9f45"/><stop offset="1" stop-color="#4a7a2a"/></linearGradient></defs>',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>']

def rect(x, y, w, h, r, fill, stroke, sw, dash):
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
        if dash:
            a += f' stroke-dasharray="{dash}"'
    return a + "/>"

def poly(pts, fill, stroke, sw):
    p = " ".join(f"{x},{y}" for x, y in pts)
    s = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="miter"' if stroke else ""
    return f'<polygon points="{p}" fill="{fill}"{s}/>'

def line(pts, stroke, sw, head):
    out_ = []
    pts = list(pts)
    dash = ' stroke-dasharray="2.2 2.6"' if head == "dot" else ""
    head = head is True
    if head:
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1); L = 9; Wd = 4.6
        bx, by = x2 - math.cos(ang) * L, y2 - math.sin(ang) * L
        pts[-1] = (bx + math.cos(ang) * 1, by + math.sin(ang) * 1)
        tip = f'<polygon points="{x2},{y2} {bx - math.sin(ang) * Wd},{by + math.cos(ang) * Wd} {bx + math.sin(ang) * Wd},{by - math.cos(ang) * Wd}" fill="{stroke}"/>'
    d = "M" + "L".join(f"{x},{y}" for x, y in pts)
    s = f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"{dash}/>'
    return s + (tip if head else "")

def chevron(x, y):
    w, h = 27, 52
    out_ = []
    for dx in (0, 9):
        pts = [(0, 0), (0.45 * w, 0), (w, h / 2), (0.45 * w, h), (0, h), (0.55 * w, h / 2)]
        pts = [(x + dx + px * 0.82, y + py) for px, py in pts]
        out_.append(poly(pts, "url(#chev)", None, 0))
    return "".join(out_)

def bubble(cx, cy, rx, ry, apex, yr, stroke):
    ax, ay = apex
    y1, y2 = yr
    def ex(yy): return cx - rx * math.sqrt(max(0, 1 - ((yy - cy) / ry) ** 2))
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffffff" stroke="{stroke}" stroke-width="1.3"/>'
    s += f'<polygon points="{ex(y1) + 1.5},{y1} {ax},{ay} {ex(y2) + 1.5},{y2}" fill="#ffffff"/>'
    s += f'<path d="M{ex(y1)},{y1}L{ax},{ay}L{ex(y2)},{y2}" fill="none" stroke="{stroke}" stroke-width="1.3" stroke-linejoin="round"/>'
    return s

def plus(x, y, fill, L):
    t = L * 0.62
    return f'<rect x="{x - L}" y="{y - t / 2}" width="{2 * L}" height="{t}" fill="{fill}"/><rect x="{x - t / 2}" y="{y - L}" width="{t}" height="{2 * L}" fill="{fill}"/>'

for r in RECTS[:5]: out.append(rect(*r))
for p in POLYS[:1] + POLYS[3:4]: out.append(poly(*p))
for r in RECTS[5:]: out.append(rect(*r))
for p in POLYS[1:3] + POLYS[4:]: out.append(poly(*p))
for l in LINES: out.append(line(*l))
for b in BUBBLES: out.append(bubble(*b))
for c in CHEVRONS: out.append(chevron(*c))
for x, y, r, fill, n in CIRCLES:
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/><text x="{x}" y="{y + 5.6}" font-family="{FONT}" font-size="15" font-weight="700" fill="#ffffff" text-anchor="middle">{n}</text>')
for p in PLUS: out.append(plus(*p))
for name, x, y, w, h in IMAGES:
    out.append(f'<image href="media/{name}.png" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none"/>')
for x0, x1, base, s, fill, bold, size in TEXTS:
    out.append(f'<text x="{x0}" y="{base}" font-family="{FONT}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{fill}" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(s)}</text>')
for base, size, segs in RUNS:
    for x, w, t, fill, bold in segs:
        out.append(f'<text x="{x}" y="{base}" font-family="{FONT}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{fill}" textLength="{w}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{escape(t)}</text>')
for x, base, s, fill in DOTS:
    out.append(f'<text x="{x}" y="{base}" font-family="{FONT}" font-size="20" font-weight="700" fill="{fill}">{s}</text>')
for x0, x1, base, inner, size in FORMULAS:
    out.append(f'<text x="{x0}" y="{base}" font-family="{SERIF}" font-size="{size}" font-style="italic" fill="#000000" textLength="{x1 - x0}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{inner}</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * PT:.2f}pt" height="{H * PT:.2f}pt">'
       + "".join(out) + "</svg>")


def publish(svg):
    """Print the SVG with live text and paths to a one-page vector PDF with a fresh Chromium profile."""
    import os, re, shutil, subprocess, tempfile
    import pymupdf

    (ROOT / "figure.svg").write_text(svg, encoding="utf-8")
    cands = [os.environ.get("FIG_CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
             "/Applications/Chromium.app/Contents/MacOS/Chromium", "chromium", "chromium-browser", "google-chrome", "msedge",
             os.path.expandvars(r"%PROGRAMFILES%\Google\Chrome\Application\chrome.exe")]
    browser = next((shutil.which(v) for v in cands if v and shutil.which(v)), None)
    if not browser:
        raise SystemExit("SVG saved. Set FIG_CHROME to Chrome, Chromium or Edge for PDF output.")
    wi, hi = W * PT / 72, H * PT / 72
    css = (f"@page {{ size: {wi}in {hi}in; margin:0 }} html,body {{ margin:0; overflow:hidden }} "
           f"svg {{ display:block; width:{wi}in; height:{hi}in }}")
    clean = re.sub(r"<[?]xml.*?[?]>", "", svg)
    with tempfile.TemporaryDirectory() as work:
        temp = Path(work)
        html = temp / "figure.html"
        html.write_text(f'<!doctype html><meta charset="utf-8"><base href="{ROOT.as_uri()}/"><style>{css}</style>{clean}', encoding="utf-8")
        pdf = temp / "figure.pdf"
        res = subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run", "--disable-background-networking",
                              "--no-pdf-header-footer", "--allow-file-access-from-files", f"--user-data-dir={temp / 'profile'}",
                              f"--print-to-pdf={pdf}", html.as_uri()], capture_output=True, timeout=120, check=False)
        if not pdf.exists():
            raise RuntimeError(res.stderr.decode(errors="replace")[-500:])
        with pymupdf.open(pdf) as doc:
            if len(doc) != 1 or not doc[0].get_text().strip():
                raise ValueError("Expected one page with selectable labels")
            doc.set_metadata({})
            doc.del_xml_metadata()
            (ROOT / "figure.pdf").write_bytes(doc.tobytes(garbage=4, deflate=True, no_new_id=True))
    print("Saved figure.svg and figure.pdf")


publish(svg)
