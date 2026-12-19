# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/StarCitizen-Schiffskauf-Planer
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       16.11.2026
# Geändert:       19.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Schiffe des Reiters „Komponenten“: eigene, stark stilisierte Draufsicht je
#   Schiff und die Einbauorte der Komponenten darin. Die Umrisse sind von Hand
#   nach eigenen Ingame-Screenshots gezeichnet (keine fremden Bildwerke), die
#   Waffenpunkte hat der Autor im eigenen Screenshot markiert; Nicht-Waffen-
#   Komponenten stehen generisch im Rumpf. Neues Schiff: Silhouette + Eintrag
#   in SHIPS; die Steckplätze selbst kommen aus den Spieldaten (komponenten.py).
# =============================================================================
"""Ships of the components tab: hand-drawn top views and mount positions.

Coordinates are pixels of the author's own top-view screenshot (3440 x 1440); each
silhouette is drawn as one half and mirrored at the hull's centre line. The page
draws the SVG from the returned path strings.
"""
from __future__ import annotations


def _mirror(pts: list[tuple[int, int]], cx: int) -> list[tuple[int, int]]:
    """Mirror points at the vertical centre line x = cx."""
    return [(2 * cx - x, y) for x, y in pts]


def _path(pts: list[tuple[int, int]], ox: int, oy: int, close: bool = True) -> str:
    """SVG path through the points, shifted by the view origin (ox, oy)."""
    return "M" + " L".join(f"{x - ox},{y - oy}" for x, y in pts) + (" Z" if close else "")


def hornet_mk2() -> dict:
    """F7C Hornet Mk II, silhouette v2 (right half, mirrored at x = 1721).

    Returns:
        Dict with viewBox, outline path, detail paths and circles (the S5 ring).
    """
    ox, oy, cx = 1300, 330, 1721
    right = [(1721, 366), (1746, 367), (1750, 400), (1768, 505), (1800, 515), (1832, 552),
             (1835, 597), (1862, 630), (1862, 648), (1865, 670), (2045, 902), (2027, 955),
             (1868, 850), (1887, 1185), (1915, 1200), (1912, 1222), (1895, 1222), (1890, 1245),
             (1882, 1246), (1845, 1165), (1721, 1162)]
    det = [_path([(1700, 420), (1742, 420), (1745, 550), (1697, 550)], ox, oy),  # canopy
           _path([(1700, 555), (1742, 555)], ox, oy, False)]
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1768, 505), (1772, 600), (1835, 597)]), ox, oy, False),  # intake
                _path(side([(1880, 700), (2032, 905)]), ox, oy, False),              # wing panel
                _path(side([(1875, 860), (2010, 935)]), ox, oy, False),              # trailing edge
                _path(side([(1800, 950), (1815, 1100)]), ox, oy, False),             # hull gap
                _path(side([(1868, 850), (1885, 1170)]), ox, oy, False)]             # boom edge
    det += [_path([(1640, 1095), (1802, 1095)], ox, oy, False),                      # deck
            _path([(1655, 945), (1787, 945), (1787, 1060), (1655, 1060)], ox, oy)]   # engine
    outline = _path(right + _mirror(right[1:-1], cx)[::-1], ox, oy)
    return {"viewBox": "60 10 780 950", "outline": outline, "details": det,
            "circles": [[cx - ox, 720 - oy, 105], [cx - ox, 720 - oy, 68]]}


def guardian_mx() -> dict:
    """Mirai Guardian MX, silhouette v1 (left half, mirrored at x = 1722).

    The screenshot was taken slightly off-centre; the left side is authoritative.

    Returns:
        Dict with viewBox, outline path, detail paths and circles (none).
    """
    ox, oy, cx = 1301, 290, 1722
    left = [(1722, 520), (1690, 523), (1665, 532), (1652, 560), (1648, 620), (1596, 625),
            (1594, 390), (1580, 345), (1562, 314), (1499, 322), (1451, 574), (1434, 615),
            (1402, 759), (1365, 815), (1356, 896), (1443, 1087), (1499, 1124), (1515, 1146),
            (1527, 1206), (1559, 1215), (1621, 1212), (1652, 1190), (1665, 1146), (1690, 1162),
            (1722, 1165)]
    det = []
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1580, 345), (1582, 1085)]), ox, oy, False),               # wing spar
                _path(side([(1452, 574), (1546, 524)]), ox, oy, False),                # upper facet
                _path(side([(1468, 721), (1546, 652)]), ox, oy, False),                # lower facet
                _path(side([(1484, 777), (1502, 1052), (1530, 1100)]), ox, oy, False), # side panel
                _path(side([(1648, 620), (1640, 1140)]), ox, oy, False),               # hull edge
                _path(side([(1515, 1146), (1585, 1130), (1655, 1146)]), ox, oy, False)]  # nacelle
    det.append(_path([(1680, 1100), (1764, 1100)], ox, oy, False))                       # tail
    outline = _path(left + _mirror(left[1:-1], cx)[::-1], ox, oy)
    return {"viewBox": "26 0 790 950", "outline": outline, "details": det, "circles": []}


def hull_b() -> dict:
    """MISC Hull B, silhouette v1 (left half, mirrored at x = 1724), accepted on 25.11.2026.

    Returns:
        Dict with viewBox, outline path, detail paths and circles (none).
    """
    ox, oy, cx = 1301, 110, 1724
    left = [(1724, 158), (1692, 168), (1665, 205), (1648, 260), (1636, 305), (1562, 325), (1556, 410),
            (1572, 440), (1572, 560), (1548, 640), (1545, 745), (1560, 760), (1560, 880), (1572, 940),
            (1600, 1030), (1632, 1085), (1650, 1095), (1724, 1095)]
    det = [_path([(1636, 305), (1812, 305), (1804, 455), (1644, 455)], ox, oy),        # canopy
           _path([(1698, 460), (1750, 460), (1750, 700), (1698, 700)], ox, oy),        # spine channel
           _path([(1655, 760), (1793, 760), (1785, 860), (1663, 860)], ox, oy),        # deck hatch
           _path([(1600, 720), (1848, 720)], ox, oy, False),                           # deck edge
           _path([(1630, 980), (1818, 980)], ox, oy, False)]                           # stern deck
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1572, 440), (1640, 470), (1645, 700)]), ox, oy, False),   # side panel
                _path(side([(1565, 750), (1590, 750), (1590, 845), (1565, 845)]), ox, oy)]  # tractor housing
    outline = _path(left + _mirror(left[1:-1], cx)[::-1], ox, oy)
    return {"viewBox": "214 28 420 978", "outline": outline, "details": det, "circles": []}


def clipper() -> dict:
    """Drake Clipper, silhouette v1 (whole outline: asymmetric, 3 racks left, 5 right), accepted 25.11.2026.

    Returns:
        Dict with viewBox, outline path, detail paths and circles (none).
    """
    ox, oy = 1150, 280
    pts = [(1700, 320), (1765, 320), (1782, 395), (1815, 640), (1840, 600), (1870, 590), (1930, 595),
           (1948, 640), (1950, 662), (2455, 660), (2460, 745), (2300, 805), (2100, 885), (1990, 935),
           (1945, 935), (1935, 968), (1860, 972), (1850, 905), (1800, 905), (1785, 960), (1765, 1000),
           (1745, 1095), (1680, 1095), (1660, 1000), (1645, 950), (1600, 930), (1560, 935), (1515, 920),
           (1500, 880), (1400, 838), (1300, 798), (1205, 760), (1195, 650), (1520, 655), (1525, 615),
           (1560, 605), (1600, 612), (1612, 640), (1632, 520), (1652, 420), (1688, 372)]
    det = [_path([(1700, 320), (1765, 320), (1765, 395), (1700, 395)], ox, oy),        # nose box
           _path([(1720, 400), (1745, 400), (1745, 900), (1720, 900)], ox, oy),        # spine
           _path([(1205, 705), (1515, 705)], ox, oy, False),                           # left wing spar
           _path([(1950, 705), (2455, 705)], ox, oy, False),                           # right wing spar
           _path([(1525, 615), (1600, 615), (1600, 925), (1525, 925)], ox, oy),        # left engine pod
           _path([(1850, 600), (1945, 600), (1945, 900), (1850, 900)], ox, oy),        # right engine pod
           _path([(1670, 1000), (1755, 1000)], ox, oy, False)]                         # stern
    return {"viewBox": "20 20 1320 840", "outline": _path(pts, ox, oy), "details": det, "circles": []}


def vulture() -> dict:
    """Drake Vulture, silhouette v1 (left half, mirrored at x = 1722), accepted on 25.11.2026.

    Returns:
        Dict with viewBox, outline path, detail paths and circles (none).
    """
    ox, oy, cx = 1300, 30, 1722
    left = [(1722, 640), (1670, 640), (1660, 660), (1602, 660), (1600, 300), (1592, 205), (1592, 65),
            (1572, 65), (1574, 205), (1507, 207), (1505, 790), (1557, 800), (1557, 935), (1452, 935),
            (1450, 1236), (1545, 1236), (1560, 1230), (1575, 1295), (1610, 1317), (1722, 1317)]
    det = [_path([(1680, 645), (1764, 645), (1764, 800), (1680, 800)], ox, oy),        # cockpit
           _path([(1640, 960), (1804, 960), (1804, 1220), (1640, 1220)], ox, oy)]      # cargo deck
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1507, 207), (1600, 207)]), ox, oy, False),                # arm tip
                _path(side([(1557, 935), (1557, 1236)]), ox, oy, False)]               # pod seam
    outline = _path(left + _mirror(left[1:-1], cx)[::-1], ox, oy)
    return {"viewBox": "120 15 610 1300", "outline": outline, "details": det, "circles": []}


def mole() -> dict:
    """Argo MOLE, silhouette v1 (left half, mirrored at x = 1720), accepted on 25.11.2026.

    Returns:
        Dict with viewBox, outline path, detail paths and circles (none).
    """
    ox, oy, cx = 1300, 50, 1720
    left = [(1720, 95), (1617, 95), (1574, 214), (1546, 293), (1503, 300), (1500, 486), (1510, 540),
            (1467, 529), (1400, 535), (1396, 914), (1381, 943), (1381, 1350), (1560, 1357),
            (1580, 1214), (1630, 1220), (1720, 1220)]
    det = [_path([(1650, 260), (1790, 260), (1760, 400), (1680, 400)], ox, oy),        # canopy
           _path([(1650, 560), (1790, 560), (1790, 1200), (1650, 1200)], ox, oy)]      # cargo spine
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1503, 300), (1546, 300)]), ox, oy, False),                # side cabin
                _path(side([(1400, 914), (1560, 914)]), ox, oy, False)]                # engine block
    outline = _path(left + _mirror(left[1:-1], cx)[::-1], ox, oy)
    return {"viewBox": "50 25 740 1310", "outline": outline, "details": det, "circles": []}


def _sym(left: list, cx: int, ox: int, oy: int) -> str:
    """Closed outline from a left half mirrored at cx."""
    return _path(left + _mirror(left[1:-1], cx)[::-1], ox, oy)


def f8c() -> dict:
    """Anvil F8C Lightning, silhouette v1 (left half, mirrored at x = 1720), accepted on 25.11.2026."""
    ox, oy, cx = 1100, 100, 1720
    left = [(1720, 150), (1668, 156), (1584, 230), (1511, 420), (1500, 470), (1420, 560), (1300, 690),
            (1229, 760), (1165, 940), (1250, 975), (1350, 1080), (1470, 1135), (1610, 1175),
            (1650, 1205), (1720, 1213)]
    det = [_path([(1690, 165), (1750, 165), (1750, 400), (1690, 400)], ox, oy)]          # canopy
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1511, 420), (1640, 470)]), ox, oy, False),                  # nose pod
                _path(side([(1300, 690), (1560, 760)]), ox, oy, False)]                   # wing panel
    return {"viewBox": "40 30 1160 1100", "outline": _sym(left, cx, ox, oy), "details": det,
            "circles": [[cx - ox, 730 - oy, 95]]}


def moth() -> dict:
    """Argo MOTH, silhouette v1 (left half, mirrored at x = 1728), accepted on 25.11.2026."""
    ox, oy, cx = 1300, 30, 1728
    left = [(1728, 64), (1646, 64), (1574, 136), (1546, 250), (1503, 257), (1500, 470), (1510, 530),
            (1403, 529), (1400, 914), (1389, 943), (1389, 1343), (1546, 1343), (1556, 1157),
            (1640, 1160), (1728, 1160)]
    det = [_path([(1660, 230), (1796, 230), (1766, 380), (1690, 380)], ox, oy),          # canopy
           _path([(1660, 560), (1796, 560), (1796, 1150), (1660, 1150)], ox, oy)]       # spine
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1503, 257), (1546, 257)]), ox, oy, False),
                _path(side([(1400, 914), (1546, 914)]), ox, oy, False)]
    return {"viewBox": "60 15 740 1320", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def wolf() -> dict:
    """Kruger L-21/L-22 Wolf, silhouette v1 (left half, mirrored at x = 1725), accepted on 25.11.2026."""
    ox, oy, cx = 1300, 250, 1725
    left = [(1725, 300), (1705, 370), (1675, 470), (1650, 560), (1620, 620), (1600, 680), (1553, 688),
            (1550, 590), (1530, 545), (1508, 540), (1488, 565), (1485, 820), (1500, 856), (1550, 856),
            (1553, 812), (1605, 850), (1640, 880), (1648, 1000), (1725, 1000)]
    det = [_path([(1712, 380), (1738, 380), (1738, 440), (1712, 440)], ox, oy)]          # canopy
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1650, 560), (1660, 880)]), ox, oy, False))               # hull edge
    return {"viewBox": "160 30 530 740", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def guardian() -> dict:
    """Mirai Guardian / Guardian QI, silhouette v1 (left half, mirrored at x = 1720), accepted on 25.11.2026."""
    ox, oy, cx = 1300, 250, 1720
    left = [(1720, 520), (1672, 528), (1655, 560), (1648, 660), (1598, 670), (1595, 330), (1582, 312),
            (1522, 312), (1508, 400), (1500, 580), (1455, 730), (1435, 810), (1440, 1050), (1470, 1100),
            (1490, 1285), (1665, 1285), (1680, 1205), (1720, 1205)]
    det = [_path([(1700, 700), (1740, 700), (1720, 870)], ox, oy)]                       # nose cone
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1595, 330), (1600, 900)]), ox, oy, False),                  # wing spar
                _path(side([(1500, 1100), (1665, 1100)]), ox, oy, False)]                # engine
    return {"viewBox": "110 40 620 1015", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def perseus() -> dict:
    """RSI Perseus, silhouette v1 (left half, mirrored at x = 1725), accepted on 26.11.2026.

    The top screenshot cuts the nose tip and the rear pods; the outline closes at the image edge.
    """
    ox, oy, cx = 1300, 0, 1725
    left = [(1725, 5), (1665, 5), (1640, 100), (1620, 200), (1570, 260), (1530, 400), (1495, 500),
            (1475, 520), (1475, 560), (1490, 600), (1470, 620), (1470, 690), (1495, 700), (1480, 760),
            (1495, 790), (1455, 800), (1440, 830), (1435, 1000), (1420, 1080), (1425, 1438), (1540, 1438),
            (1545, 1300), (1590, 1330), (1640, 1370), (1725, 1370)]
    det = [_path([(1650, 195), (1800, 195), (1770, 320), (1680, 320)], ox, oy),          # forward turret deck
           _path([(1650, 620), (1800, 620), (1800, 1100), (1650, 1100)], ox, oy)]       # central block
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1570, 260), (1640, 600)]), ox, oy, False),                  # wing seam
                _path(side([(1440, 830), (1640, 830)]), ox, oy, False),                  # aft section
                _path(side([(1425, 1100), (1540, 1100)]), ox, oy, False)]                # pod
    return {"viewBox": "90 0 680 1445", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def vanguard_warden() -> dict:
    """Aegis Vanguard Warden, silhouette v1 (left half, mirrored at x = 1700), accepted on 26.11.2026."""
    ox, oy, cx = 1100, 180, 1700
    left = [(1700, 229), (1670, 267), (1650, 347), (1630, 367), (1625, 520), (1574, 520), (1566, 437),
            (1530, 420), (1499, 433), (1490, 480), (1470, 587), (1417, 607), (1160, 773), (1160, 853),
            (1397, 773), (1470, 767), (1483, 800), (1490, 1013), (1350, 1387), (1343, 1440), (1443, 1440),
            (1500, 1250), (1550, 1287), (1590, 1213), (1657, 1093), (1680, 1000), (1700, 1000)]
    det = [_path([(1675, 520), (1725, 520), (1725, 620), (1675, 620)], ox, oy),          # canopy
           _path([(1677, 287), (1723, 287), (1723, 333), (1677, 333)], ox, oy)]          # gun box at the nose
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1530, 420), (1530, 700)]), ox, oy, False))              # engine pod
    return {"viewBox": "40 30 1120 1250", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def pisces_c8x() -> dict:
    """Anvil C8X Pisces Expedition, silhouette v1 (left half, mirrored at x = 1722), accepted on 26.11.2026."""
    ox, oy, cx = 1300, 150, 1722
    left = [(1722, 213), (1615, 213), (1580, 240), (1545, 320), (1500, 467), (1462, 580), (1450, 760),
            (1360, 920), (1375, 1120), (1505, 1165), (1640, 1205), (1660, 1250), (1722, 1250)]
    det = [_path([(1630, 215), (1814, 215), (1795, 365), (1649, 365)], ox, oy)]          # canopy
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1462, 580), (1560, 900)]), ox, oy, False))
    return {"viewBox": "40 40 765 1080", "outline": _sym(left, cx, ox, oy), "details": det,
            "circles": [[cx - ox, 780 - oy, 105]]}


def pisces_c8r() -> dict:
    """Anvil C8R Pisces Rescue, silhouette v1 (left half, mirrored at x = 1712), accepted on 26.11.2026."""
    ox, oy, cx = 1250, 150, 1712
    left = [(1712, 207), (1627, 207), (1590, 250), (1557, 333), (1500, 453), (1480, 600), (1470, 747),
            (1450, 813), (1293, 955), (1300, 975), (1490, 1150), (1540, 1172), (1640, 1195), (1712, 1205)]
    det = [_path([(1630, 215), (1794, 215), (1780, 360), (1644, 360)], ox, oy)]          # canopy
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1470, 747), (1560, 1000)]), ox, oy, False))
    return {"viewBox": "25 40 875 1035", "outline": _sym(left, cx, ox, oy), "details": det,
            "circles": [[cx - ox, 800 - oy, 95]]}


def arrow() -> dict:
    """Anvil Arrow, silhouette v1 (left half, mirrored at x = 1722), accepted on 26.11.2026."""
    ox, oy, cx = 1380, 380, 1722
    left = [(1722, 427), (1700, 487), (1687, 573), (1620, 627), (1433, 1027), (1427, 1055), (1487, 1050),
            (1560, 1003), (1487, 1200), (1500, 1205), (1590, 1130), (1650, 1005), (1722, 1020)]
    det = [_path([(1705, 600), (1739, 600), (1739, 720), (1705, 720)], ox, oy)]          # canopy
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1620, 627), (1640, 1000)]), ox, oy, False))
    return {"viewBox": "30 30 625 815", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def cutlass_red() -> dict:
    """Drake Cutlass Red, silhouette v1 (left half, mirrored at x = 1722), accepted on 26.11.2026."""
    ox, oy, cx = 1250, 220, 1722
    left = [(1722, 265), (1690, 270), (1675, 330), (1664, 364), (1480, 379), (1429, 331), (1415, 335),
            (1420, 629), (1464, 600), (1464, 543), (1600, 543), (1586, 643), (1557, 700), (1557, 880),
            (1464, 905), (1330, 880), (1307, 1000), (1314, 1290), (1379, 1305), (1440, 1120), (1557, 1150),
            (1557, 1257), (1664, 1343), (1722, 1357)]
    det = [_path([(1690, 300), (1754, 300), (1754, 430), (1690, 430)], ox, oy)]          # cockpit
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1440, 1120), (1440, 900)]), ox, oy, False))             # pod seam
    return {"viewBox": "40 30 865 1125", "outline": _sym(left, cx, ox, oy), "details": det,
            "circles": [[cx - ox, 615 - oy, 45]]}


def reclaimer() -> dict:
    """Aegis Reclaimer, silhouette v1 (left half, mirrored at x = 1712), accepted on 26.11.2026."""
    ox, oy, cx = 1300, 180, 1712
    left = [(1712, 243), (1686, 250), (1664, 290), (1650, 420), (1630, 440), (1590, 465), (1490, 480),
            (1460, 490), (1371, 493), (1371, 629), (1420, 640), (1450, 665), (1590, 665), (1586, 700),
            (1430, 705), (1420, 780), (1445, 821), (1586, 821), (1600, 857), (1600, 1371), (1640, 1385),
            (1712, 1390)]
    det = [_path([(1640, 880), (1784, 880), (1784, 1360), (1640, 1360)], ox, oy)]        # salvage deck
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det += [_path(side([(1590, 465), (1590, 665)]), ox, oy, False),                 # arm roots
                _path(side([(1586, 700), (1586, 821)]), ox, oy, False)]
    return {"viewBox": "50 40 725 1190", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}

def nomad() -> dict:
    """Consolidated Outland Nomad, silhouette v1 (left half, mirrored at x = 1725), accepted on 09.12.2026."""
    ox, oy, cx = 1300, 250, 1725
    left = [(1725, 295), (1708, 295), (1702, 352), (1600, 350), (1355, 655), (1395, 870), (1450, 820),
            (1550, 1055), (1408, 1390), (1425, 1395), (1560, 1120), (1562, 1340), (1575, 1340),
            (1600, 1180), (1630, 1250), (1725, 1250)]
    det = [_path([(1630, 940), (1820, 940), (1820, 1250), (1630, 1250)], ox, oy)]        # cargo deck
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1600, 350), (1550, 1055)]), ox, oy, False))             # hull edge
    return {"viewBox": "25 15 800 1160", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def star_runner() -> dict:
    """Crusader Mercury Star Runner, silhouette v1 (whole outline: cockpit block left of the centre,
    hull right), accepted on 09.12.2026."""
    ox, oy = 1150, 60
    pts = [(1690, 108), (1755, 108), (1765, 128), (1905, 212), (1935, 380), (1950, 440), (2000, 560),
           (2060, 690), (2230, 755), (2235, 800), (2200, 1010), (2130, 1120), (2060, 1170), (2020, 1190),
           (2010, 1270), (1960, 1300), (1790, 1340), (1650, 1340), (1480, 1300), (1430, 1260), (1420, 1190),
           (1370, 1170), (1300, 1110), (1230, 920), (1210, 770), (1215, 745), (1360, 680), (1450, 450),
           (1480, 355), (1485, 270), (1570, 270), (1575, 330), (1650, 330), (1665, 130)]
    det = [_path([(1665, 545), (1755, 545), (1755, 640), (1665, 640)], ox, oy),          # hatch
           _path([(1665, 730), (1765, 730), (1765, 900), (1665, 900)], ox, oy)]          # turret well
    return {"viewBox": "30 18 1085 1292", "outline": _path(pts, ox, oy), "details": det,
            "circles": [[1848 - ox, 612 - oy, 48]]}


def freelancer() -> dict:
    """MISC Freelancer, silhouette v1 (left half, mirrored at x = 1720), accepted on 09.12.2026."""
    ox, oy, cx = 1300, 100, 1720
    left = [(1720, 150), (1675, 165), (1655, 260), (1648, 400), (1600, 480), (1592, 640), (1580, 690),
            (1495, 695), (1490, 880), (1375, 1030), (1370, 1225), (1440, 1255), (1495, 1200), (1570, 1195),
            (1590, 1100), (1615, 1100), (1620, 1230), (1670, 1275), (1720, 1280)]
    det = [_path([(1690, 1040), (1750, 1040), (1750, 1130), (1690, 1130)], ox, oy)]      # rear turret
    for side in (lambda p: p, lambda p: _mirror(p, cx)):
        det.append(_path(side([(1580, 690), (1580, 1195)]), ox, oy, False))             # nacelle seam
    return {"viewBox": "40 20 760 1190", "outline": _sym(left, cx, ox, oy), "details": det,
            "circles": [[cx - ox, 545 - oy, 40]]}


def prospector() -> dict:
    """MISC Prospector, silhouette v1 (left half, mirrored at x = 1722), accepted on 09.12.2026."""
    ox, oy, cx = 1350, 200, 1722
    left = [(1722, 235), (1660, 250), (1615, 300), (1605, 450), (1570, 510), (1520, 515), (1518, 560),
            (1560, 575), (1600, 610), (1500, 630), (1495, 870), (1610, 880), (1590, 935), (1490, 935),
            (1440, 915), (1385, 940), (1390, 1010), (1440, 1060), (1480, 1060), (1500, 1015), (1560, 1010),
            (1565, 1240), (1610, 1320), (1722, 1335)]
    det = [_path([(1680, 270), (1764, 270), (1764, 600), (1680, 600)], ox, oy),          # canopy spine
           _path([(1640, 900), (1804, 900), (1804, 1000), (1640, 1000)], ox, oy)]        # cargo frame
    return {"viewBox": "5 5 734 1160", "outline": _sym(left, cx, ox, oy), "details": det, "circles": []}


def super_hornet() -> dict:
    """Anvil F7C-M Super Hornet Mk II, silhouette v1 (left half, mirrored at x = 1722; wings swept back as
    parked), accepted on 09.12.2026."""
    ox, oy, cx = 1300, 290, 1722
    left = [(1722, 330), (1700, 345), (1676, 400), (1668, 530), (1655, 555), (1600, 590), (1565, 640),
            (1552, 720), (1550, 770), (1365, 955), (1372, 968), (1425, 985), (1585, 870), (1590, 1200),
            (1540, 1240), (1565, 1300), (1600, 1300), (1618, 1180), (1722, 1180)]
    return {"viewBox": "35 10 774 1030", "outline": _sym(left, cx, ox, oy), "details": [],
            "circles": [[cx - ox, 730 - oy, 95]]}


def scythe() -> dict:
    """Vanduul Scythe, silhouette v1 (whole outline: large wing on the right, gun boom on the left),
    accepted on 09.12.2026."""
    ox, oy = 1500, 160
    pts = [(1728, 588), (1752, 605), (1770, 660), (1785, 740), (1830, 760), (1880, 750), (1955, 735),
           (1970, 600), (1965, 400), (1975, 215), (2010, 195), (2045, 210), (2070, 210), (2100, 330),
           (2125, 480), (2135, 640), (2140, 830), (2130, 930), (2080, 930), (2030, 960), (1960, 1010),
           (1880, 1050), (1855, 1000), (1855, 1140), (1840, 1230), (1760, 1240), (1735, 1180),
           (1700, 1240), (1640, 1240), (1625, 1150), (1615, 930), (1600, 860), (1560, 880), (1545, 830),
           (1545, 650), (1560, 600), (1575, 460), (1580, 400), (1600, 395), (1605, 460), (1605, 600),
           (1620, 720), (1660, 780), (1690, 760), (1700, 660), (1710, 610)]
    return {"viewBox": "15 5 655 1105", "outline": _path(pts, ox, oy), "details": [], "circles": []}


def starfarer() -> dict:
    """MISC Starfarer (and Gemini, same hull), silhouette v1 (left half, mirrored at x = 1718), accepted on
    09.12.2026."""
    ox, oy, cx = 1480, 240, 1718
    left = [(1718, 278), (1690, 282), (1668, 310), (1665, 375), (1620, 375), (1603, 395), (1600, 470), (1555, 470),
            (1535, 500), (1530, 760), (1550, 800), (1600, 800), (1600, 835), (1560, 835), (1540, 860), (1535, 1020),
            (1550, 1080), (1580, 1085), (1600, 1100), (1610, 1200), (1625, 1250), (1665, 1250), (1670, 1200),
            (1718, 1200)]
    return {"viewBox": "20 8 436 1032", "outline": _sym(left, cx, ox, oy), "details": [], "circles": []}


def asgard() -> dict:
    """Anvil Asgard, silhouette v1 (left half, mirrored at x = 1710), accepted on 09.12.2026."""
    ox, oy, cx = 1270, 220, 1710
    left = [(1710, 251), (1678, 253), (1667, 303), (1591, 300), (1578, 326), (1530, 450), (1500, 450), (1428, 448),
            (1422, 553), (1511, 553), (1522, 587), (1378, 648), (1372, 742), (1528, 781), (1567, 798), (1428, 870),
            (1394, 862), (1300, 864), (1300, 987), (1394, 998), (1422, 998), (1572, 1048), (1572, 1176),
            (1417, 1198), (1417, 1259), (1578, 1259), (1633, 1314), (1710, 1314)]
    return {"viewBox": "0 1 880 1123", "outline": _sym(left, cx, ox, oy), "details": [], "circles": []}


def corsair() -> dict:
    """Drake Corsair, silhouette v1 (whole outline: wings folded up in the hangar, seen in perspective),
    accepted on 18.12.2026."""
    ox, oy = 1100, 280
    pts = [(1700, 318), (1730, 335), (1760, 365), (1790, 400), (1796, 470), (1840, 500), (1847, 640),
           (1870, 655), (1880, 715), (1950, 727), (2400, 866), (2425, 930), (2412, 984), (2040, 972),
           (1962, 966), (1912, 972), (1850, 945), (1848, 1170), (1835, 1193), (1640, 1193), (1607, 1170),
           (1607, 990), (1512, 984), (1450, 968), (1137, 984), (1137, 952), (1150, 934), (1462, 765),
           (1500, 727), (1580, 727), (1607, 700), (1613, 600), (1627, 470), (1640, 420), (1660, 360),
           (1680, 330)]
    return {"viewBox": "17 18 1328 915", "outline": _path(pts, ox, oy), "details": [], "circles": []}


def avenger() -> dict:
    """Aegis Avenger Titan, silhouette v1 (left half, mirrored at x = 1720), accepted on 18.12.2026."""
    ox, oy, cx = 1330, 360, 1720
    left = [(1720, 395), (1695, 405), (1672, 440), (1650, 470), (1600, 560), (1540, 680), (1470, 800),
            (1410, 905), (1385, 960), (1373, 1060), (1385, 1110), (1400, 1122), (1600, 1152), (1628, 1215),
            (1650, 1268), (1720, 1272)]
    return {"viewBox": "23 15 734 917", "outline": _sym(left, cx, ox, oy), "details": [], "circles": []}


def m60() -> dict:
    """Origin M60, silhouette v1 (left half, mirrored at x = 1716), accepted on 19.12.2026."""
    ox, oy, cx = 1230, 300, 1716
    left = [(1716, 335), (1700, 338), (1610, 342), (1606, 362), (1690, 372), (1672, 450), (1640, 535),
            (1600, 570), (1580, 600), (1573, 700), (1570, 800), (1545, 862), (1262, 830), (1256, 870),
            (1260, 900), (1500, 1072), (1535, 1095), (1562, 1125), (1580, 1170), (1590, 1200), (1585, 1320),
            (1716, 1320)]
    return {"viewBox": "6 15 960 1025", "outline": _sym(left, cx, ox, oy), "details": [], "circles": []}


#: Ships of the tab, in display order. Keys are slugs of the Star Citizen Wiki API.
#: ``short``: display name "[Hersteller] [Schiffsname]" (as UEX ``name_full``; fallback if UEX has no match);
#: ``anch``: generic mount positions per component type and side (L/R/C list);
#: ``panch``: exact positions per port (``pos`` oben/unten/nase, ``low`` = underside, drawn
#: dashed, ``col`` = card column only). ``extra``: ports the data marks as turret or module
#: mounts, offered with the parts of ``siblings`` (variants of the same hull). ``show_fixed``:
#: built-in guns get a card marked "fest" (see ``komponenten.slots``). ``img``: slug of the
#: picture to show when the ship has none of its own (a variant with the same hull).
SHIPS: dict[str, dict] = {
    "f7c-hornet-mk-ii": {
        "short": "Anvil F7C Hornet Mk II", "sil": hornet_mk2,
        # Weapons as marked by the author on his own screenshot (15.11.2026), rest generic.
        "anch": {"WeaponGun": {"L": [188, 430], "R": [654, 430]},
                 "MissileLauncher": {"L": [290, 430], "R": [540, 430]},
                 "Shield": {"L": [380, 560], "R": [462, 560]},
                 "Cooler": {"L": [372, 740], "R": [470, 740]},
                 "PowerPlant": {"C": [[398, 680], [444, 680]]},
                 "QuantumDrive": {"C": [[421, 790]]}, "Radar": {"C": [[421, 120]]}},
        "panch": {"hardpoint_weapon_nose": {"xy": [421, 42], "pos": "nase"},
                  "hardpoint_weapon_center": {"xy": [421, 375], "pos": "oben", "col": "R"}},
        "extra": {"hardpoint_weapon_nose": "Turret", "hardpoint_weapon_center": "Mount"},
        "siblings": ["f7a-hornet-mk-ii", "f7c-m-super-hornet-mk-ii",
                     "f7c-m-hornet-heartseeker-mk-ii", "f7c-s-hornet-ghost-mk-ii",
                     "f7c-r-hornet-tracker-mk-ii"],
    },
    "guardian-mx": {
        "short": "Mirai Guardian MX", "sil": guardian_mx,
        "anch": {},
        # Weapons 1-6 as marked by the author (16.11.2026, top, front and side view).
        "panch": {
            "hardpoint_weapon_wing_top_left": {"xy": [286, 245], "pos": "oben"},
            "hardpoint_weapon_wing_top_right": {"xy": [556, 245], "pos": "oben"},
            "hardpoint_weapon_wing_bottom_left": {"xy": [286, 272], "pos": "unten", "low": True},
            "hardpoint_weapon_wing_bottom_right": {"xy": [556, 272], "pos": "unten", "low": True},
            "hardpoint_missile_top_left": {"xy": [197, 340]},
            "hardpoint_missile_top_right": {"xy": [645, 340]},
            "hardpoint_radar": {"xy": [421, 245]},
            "hardpoint_shield_generator_01": {"xy": [395, 420], "col": "L"},
            "hardpoint_shield_generator_02": {"xy": [447, 420], "col": "R"},
            "hardpoint_power_plant_s2": {"xy": [405, 760]},
            "hardpoint_cooler_s1": {"xy": [395, 640], "col": "L"},
            "hardpoint_cooler_s2": {"xy": [447, 640], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [437, 820]},
        },
    },
    "misc-hull-b": {
        "short": "MISC Hull B", "sil": hull_b,
        "anch": {},
        # Weapons 1-4 and tractor beams 5/6 as marked by the author (25.11.2026, top, side and
        # front view). Other components generic in the hull.
        "panch": {
            "hardpoint_weapon_left": {"xy": [329, 190], "pos": "unten", "low": True},
            "hardpoint_weapon_right": {"xy": [517, 190], "pos": "unten", "low": True},
            "weapon_left": {"xy": [410, 510], "pos": "oben"},
            "weapon_right": {"xy": [436, 510], "pos": "oben"},
            "hardpoint_missile_rack": {"xy": [423, 65], "pos": "unten", "low": True},
            "hardpoint_tractor_beam_left": {"xy": [277, 680]},
            "hardpoint_tractor_beam_right": {"xy": [569, 680]},
            "hardpoint_radar": {"xy": [423, 140]},
            "hardpoint_shield_generator_front_left": {"xy": [299, 370], "col": "L"},
            "hardpoint_shield_generator_front_right": {"xy": [547, 370], "col": "R"},
            "hardpoint_shield_generator_rear_left": {"xy": [299, 590], "col": "L"},
            "hardpoint_shield_generator_rear_right": {"xy": [547, 590], "col": "R"},
            "hardpoint_cooler_left": {"xy": [319, 790], "col": "L"},
            "hardpoint_cooler_right": {"xy": [529, 790], "col": "R"},
            "hardpoint_power_plant": {"xy": [423, 690]},
            "hardpoint_quantum_drive": {"xy": [423, 890]},
        },
    },
    "clipper": {
        "short": "Drake Clipper", "sil": clipper,
        "anch": {},
        # All 12 weapons as marked by the author (25.11.2026), all on the underside. The data does
        # not say which rack sits inside: racks are numbered from the hull outwards (left_1..3,
        # right_1..5), as the author numbered them. Other components generic in the hull.
        "panch": {
            "hardpoint_weapon_left": {"xy": [540, 85], "pos": "unten", "low": True},
            "hardpoint_weapon_right": {"xy": [625, 85], "pos": "unten", "low": True},
            "hardpoint_weapon_wing_left": {"xy": [355, 410], "pos": "unten", "low": True},
            "hardpoint_weapon_wing_right": {"xy": [805, 410], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left_1": {"xy": [290, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left_2": {"xy": [220, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left_3": {"xy": [150, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right_1": {"xy": [930, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right_2": {"xy": [990, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right_3": {"xy": [1059, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right_4": {"xy": [1140, 425], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right_5": {"xy": [1222, 425], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [582, 160]},
            "hardpoint_shield_generator_1": {"xy": [548, 330], "col": "L"},
            "hardpoint_shield_generator_2": {"xy": [618, 330], "col": "R"},
            "hardpoint_cooler": {"xy": [582, 480]},
            "hardpoint_power_plant_1": {"xy": [548, 600], "col": "L"},
            "hardpoint_power_plant_2": {"xy": [618, 600], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [582, 740]},
        },
    },
    "vulture": {
        "short": "Drake Vulture", "sil": vulture,
        "anch": {},
        # Guns 1/2 and salvage heads 3/4 as marked by the author (25.11.2026).
        "panch": {
            "hardpoint_weapon_nose_left": {"xy": [300, 760]},
            "hardpoint_weapon_nose_right": {"xy": [544, 760]},
            "hardpoint_salvage_arm_left": {"xy": [282, 110]},
            "hardpoint_salvage_arm_right": {"xy": [562, 110]},
            "hardpoint_radar": {"xy": [422, 670]},
            "hardpoint_shield_generator_left": {"xy": [310, 970], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [534, 970], "col": "R"},
            "hardpoint_shield_generator_rear": {"xy": [422, 1250]},
            "hardpoint_cooler_left": {"xy": [200, 1050], "col": "L"},
            "hardpoint_cooler_right": {"xy": [644, 1050], "col": "R"},
            "hardpoint_power_plant_01": {"xy": [390, 1070], "col": "L"},
            "hardpoint_power_plant_02": {"xy": [454, 1070], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [422, 1150]},
        },
    },
    "mole": {
        "short": "Argo MOLE", "sil": mole,
        "anch": {},
        # Guns 1/2 and mining lasers 3-5 as marked by the author (25.11.2026).
        "panch": {
            "hardpoint_gun_left": {"xy": [290, 200], "pos": "oben"},
            "hardpoint_gun_right": {"xy": [550, 200], "pos": "oben"},
            "hardpoint_mining_cab_front": {"xy": [420, 60], "pos": "unten", "low": True},
            "hardpoint_mining_cab_left": {"xy": [190, 570]},
            "hardpoint_mining_cab_right": {"xy": [650, 570]},
            "hardpoint_radar": {"xy": [420, 400]},
            "hardpoint_radar_cab_front": {"xy": [420, 95]},
            "hardpoint_radar_cab_left": {"xy": [190, 610], "col": "L"},
            "hardpoint_radar_cab_right": {"xy": [650, 610], "col": "R"},
            "hardpoint_shield_generator_left": {"xy": [300, 650], "col": "L"},
            "hardpoint_cooler": {"xy": [420, 850]},
            "hardpoint_power_plant": {"xy": [420, 1000]},
            "hardpoint_quantum_drive": {"xy": [420, 1130]},
        },
    },
    "f8c-lightning": {
        "short": "Anvil F8C Lightning", "sil": f8c,
        "anch": {},
        # Marked by the author 25.11.2026: 1-6 guns (underside), 7 turret, 8/9 built-in racks.
        "panch": {
            "hardpoint_weapon_left_nose": {"xy": [540, 140], "pos": "unten", "low": True},
            "hardpoint_weapon_right_nose": {"xy": [700, 140], "pos": "unten", "low": True},
            "hardpoint_weapon_left_wing_inner": {"xy": [340, 580], "pos": "unten", "low": True},
            "hardpoint_weapon_right_wing_inner": {"xy": [900, 580], "pos": "unten", "low": True},
            "hardpoint_weapon_left_wing_outer": {"xy": [200, 680], "pos": "unten", "low": True},
            "hardpoint_weapon_right_wing_outer": {"xy": [1040, 680], "pos": "unten", "low": True},
            "hardpoint_weapon_turret": {"xy": [620, 630], "pos": "oben"},
            "hardpoint_weapon_missilerack_left": {"xy": [490, 560], "pos": "oben"},
            "hardpoint_weapon_missilerack_right": {"xy": [750, 560], "pos": "oben"},
            "hardpoint_radar": {"xy": [620, 80]},
            "hardpoint_shield_generator_A": {"xy": [560, 800], "col": "L"},
            "hardpoint_shield_generator_B": {"xy": [680, 800], "col": "R"},
            "hardpoint_powerplant": {"xy": [620, 900]},
            "hardpoint_cooler_left": {"xy": [500, 950], "col": "L"},
            "hardpoint_cooler_right": {"xy": [740, 950], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [620, 1050]},
        },
    },
    "moth": {
        "short": "Argo MOTH", "sil": moth,
        "anch": {},
        # Marked by the author 25.11.2026: guns, 3 salvage heads, top missile turret (built-in launcher).
        "panch": {
            "hardpoint_gun_left": {"xy": [255, 390]},
            "hardpoint_gun_right": {"xy": [601, 390]},
            "hardpoint_mining_cab_front": {"xy": [428, 80], "pos": "unten", "low": True},
            "hardpoint_mining_cab_left": {"xy": [190, 670]},
            "hardpoint_mining_cab_right": {"xy": [666, 670]},
            "hardpoint_turret_top": {"xy": [428, 440], "pos": "oben"},
            "hardpoint_radar": {"xy": [428, 250]},
            "hardpoint_shield_generator_left": {"xy": [300, 560], "col": "L"},
            "hardpoint_cooler": {"xy": [428, 900]},
            "hardpoint_power_plant": {"xy": [428, 1050]},
            "hardpoint_quantum_drive": {"xy": [428, 1200]},
        },
    },
    "l-21-wolf": {
        "short": "Kruger L-21 Wolf", "sil": wolf,
        "anch": {},
        # Marked by the author 25.11.2026 (same ports as the L-22): guns underside, built-in racks.
        "panch": {
            "hardpoint_weapon_left": {"xy": [355, 340], "pos": "unten", "low": True},
            "hardpoint_weapon_right": {"xy": [495, 340], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left": {"xy": [290, 440]},
            "hardpoint_missile_rack_right": {"xy": [560, 440]},
            "hardpoint_radar": {"xy": [425, 160]},
            "hardpoint_shield_generator_left": {"xy": [330, 520], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [520, 520], "col": "R"},
            "hardpoint_cooler_left": {"xy": [300, 600], "col": "L"},
            "hardpoint_cooler_right": {"xy": [550, 600], "col": "R"},
            "hardpoint_power_plant": {"xy": [425, 620]},
            "hardpoint_quantum_drive": {"xy": [425, 700]},
        },
    },
    "l-22-alpha-wolf": {
        "short": "Kruger L-22 Alpha Wolf", "sil": wolf, "img": "l-21-wolf",
        "anch": {},
        # Same hull and ports as the L-21 Wolf.
        "panch": {
            "hardpoint_weapon_left": {"xy": [355, 340], "pos": "unten", "low": True},
            "hardpoint_weapon_right": {"xy": [495, 340], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left": {"xy": [290, 440]},
            "hardpoint_missile_rack_right": {"xy": [560, 440]},
            "hardpoint_radar": {"xy": [425, 160]},
            "hardpoint_shield_generator_left": {"xy": [330, 520], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [520, 520], "col": "R"},
            "hardpoint_cooler_left": {"xy": [300, 600], "col": "L"},
            "hardpoint_cooler_right": {"xy": [550, 600], "col": "R"},
            "hardpoint_power_plant": {"xy": [425, 620]},
            "hardpoint_quantum_drive": {"xy": [425, 700]},
        },
    },
    "guardian": {
        "short": "Mirai Guardian", "sil": guardian,
        "anch": {},
        # Marked by the author 25.11.2026: guns, racks top (3/4) and bottom (5/6).
        "panch": {
            "hardpoint_gun_left": {"xy": [305, 210]},
            "hardpoint_gun_right": {"xy": [535, 210]},
            "hardpoint_missile_top_left": {"xy": [230, 580], "pos": "oben"},
            "hardpoint_missile_top_right": {"xy": [610, 580], "pos": "oben"},
            "hardpoint_missile_bottom_left": {"xy": [170, 600], "pos": "unten", "low": True},
            "hardpoint_missile_bottom_right": {"xy": [670, 600], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [420, 330]},
            "hardpoint_shield_generator": {"xy": [420, 500]},
            "hardpoint_cooler": {"xy": [420, 650]},
            "hardpoint_power_plant_1": {"xy": [380, 800], "col": "L"},
            "hardpoint_power_plant_2": {"xy": [460, 800], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [420, 900]},
        },
    },
    "guardian-qi": {
        "short": "Mirai Guardian QI", "sil": guardian, "img": "guardian",
        "anch": {},
        # Same hull and ports as the Guardian.
        "panch": {
            "hardpoint_gun_left": {"xy": [305, 210]},
            "hardpoint_gun_right": {"xy": [535, 210]},
            "hardpoint_missile_top_left": {"xy": [230, 580], "pos": "oben"},
            "hardpoint_missile_top_right": {"xy": [610, 580], "pos": "oben"},
            "hardpoint_missile_bottom_left": {"xy": [170, 600], "pos": "unten", "low": True},
            "hardpoint_missile_bottom_right": {"xy": [670, 600], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [420, 330]},
            "hardpoint_shield_generator": {"xy": [420, 500]},
            "hardpoint_cooler": {"xy": [420, 650]},
            "hardpoint_power_plant_1": {"xy": [380, 800], "col": "L"},
            "hardpoint_power_plant_2": {"xy": [460, 800], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [420, 900]},
        },
    },
    "perseus": {
        "short": "RSI Perseus", "sil": perseus, "show_fixed": True,
        "anch": {},
        # Marked by the author 25.11.2026 (top, side and front view); numbers of the top view
        # matched to the side and front view on 26.11.2026. Manned turrets: S8 cannons built in,
        # S3 guns swappable; point defence built in; torpedo camera has no weapon (no card).
        "panch": {
            "hardpoint_turret_manned_top": {"xy": [420, 270], "pos": "oben"},
            "hardpoint_turret_remote_top": {"xy": [420, 920], "pos": "oben"},
            "hardpoint_pdc_top_left": {"xy": [260, 330], "pos": "oben"},
            "hardpoint_pdc_top_right": {"xy": [570, 350], "pos": "oben"},
            "hardpoint_pdc_rear_top": {"xy": [425, 1330], "pos": "oben"},
            "hardpoint_torpedo_rack_l": {"xy": [350, 510]},
            "hardpoint_torpedo_rack_r": {"xy": [480, 510]},
            "hardpoint_turret_manned_bottom": {"xy": [430, 1060], "pos": "unten", "low": True},
            "hardpoint_turret_remote_bottom": {"xy": [400, 150], "pos": "unten", "low": True},
            "hardpoint_pdc_bottom_left": {"xy": [170, 550], "pos": "unten", "low": True},
            "hardpoint_pdc_bottom_right": {"xy": [660, 550], "pos": "unten", "low": True},
            "hardpoint_pdc_rear_bottom": {"xy": [470, 1360], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [425, 80]},
            "hardpoint_shield_generator_1": {"xy": [330, 700], "col": "L"},
            "hardpoint_shield_generator_2": {"xy": [520, 700], "col": "R"},
            "hardpoint_power_plant_1": {"xy": [330, 790], "col": "L"},
            "hardpoint_power_plant_2": {"xy": [520, 790], "col": "R"},
            "hardpoint_cooler_1": {"xy": [250, 950], "col": "L"},
            "hardpoint_cooler_2": {"xy": [600, 950], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [425, 1200]},
        },
    },
    "vanguard-warden": {
        "short": "Aegis Vanguard Warden", "sil": vanguard_warden,
        "anch": {},
        # Marked by the author 26.11.2026: 1 nose gun S5; 2-5 the four S2 guns in the box at the nose, packed
        # like the four on a die (data without positions: fixed_001-004 in the author's order); 6 turret;
        # 7-10 built-in racks under the wings.
        "panch": {
            "hardpoint_weapon_gun_nose": {"xy": [600, 65], "pos": "nase", "low": True},
            "hardpoint_weapon_gun_nose_fixed_001": {"xy": [588, 118], "pos": "nase", "low": True},
            "hardpoint_weapon_gun_nose_fixed_002": {"xy": [588, 142], "pos": "nase", "low": True},
            "hardpoint_weapon_gun_nose_fixed_003": {"xy": [612, 118], "pos": "nase", "low": True},
            "hardpoint_weapon_gun_nose_fixed_004": {"xy": [612, 142], "pos": "nase", "low": True},
            "turret_left": {"xy": [600, 400], "pos": "oben"},
            "turret_right": {"xy": [600, 400], "pos": "oben"},
            "hardpoint_weapon_missilerack_left_inner": {"xy": [420, 573], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_right_inner": {"xy": [780, 573], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_left_rear": {"xy": [347, 573], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_right_rear": {"xy": [853, 573], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [600, 330]},
            "hardpoint_shield_generator_001": {"xy": [560, 650], "col": "L"},
            "hardpoint_shield_generator_002": {"xy": [640, 650], "col": "R"},
            "hardpoint_cooler_left": {"xy": [440, 700], "col": "L"},
            "hardpoint_cooler_right": {"xy": [760, 700], "col": "R"},
            "hardpoint_powerplant_middle": {"xy": [600, 730]},
            "hardpoint_quantum_drive": {"xy": [600, 790]},
        },
    },
    "c8x-pisces-expedition": {
        "short": "Anvil C8X Pisces Expedition", "sil": pisces_c8x,
        "anch": {},
        # Marked by the author 26.11.2026: 1/2 nose guns, 3/4 wing guns, 5/6 racks underneath.
        "panch": {
            "hardpoint_weapon_gun_left": {"xy": [352, 70], "pos": "nase"},
            "hardpoint_weapon_gun_right": {"xy": [492, 70], "pos": "nase"},
            "hardpoint_weapon_gun_wing_left": {"xy": [125, 710]},
            "hardpoint_weapon_gun_wing_right": {"xy": [719, 710]},
            "hardpoint_weapon_missile_left": {"xy": [230, 640], "pos": "unten", "low": True},
            "hardpoint_weapon_missile_right": {"xy": [614, 640], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [422, 280]},
            "hardpoint_shield_generator": {"xy": [422, 470]},
            "hardpoint_quantum_drive": {"xy": [422, 860]},
            "hardpoint_power_plant": {"xy": [422, 960]},
            "hardpoint_cooler": {"xy": [422, 1040]},
        },
    },
    "c8r-pisces-rescue": {
        "short": "Anvil C8R Pisces Rescue", "sil": pisces_c8r,
        "anch": {},
        # Marked by the author 26.11.2026: 1/2 nose guns, 3/4 racks on the side pods (no wing guns).
        "panch": {
            "hardpoint_weapon_gun_left": {"xy": [395, 65], "pos": "nase"},
            "hardpoint_weapon_gun_right": {"xy": [529, 65], "pos": "nase"},
            "hardpoint_weapon_missile_left": {"xy": [220, 720]},
            "hardpoint_weapon_missile_right": {"xy": [704, 720]},
            "hardpoint_radar": {"xy": [462, 260]},
            "hardpoint_shield_generator": {"xy": [462, 480]},
            "hardpoint_quantum_drive": {"xy": [462, 880]},
            "hardpoint_power_plant": {"xy": [462, 960]},
            "hardpoint_cooler": {"xy": [462, 1020]},
        },
    },
    "arrow": {
        "short": "Anvil Arrow", "sil": arrow,
        "anch": {},
        # Marked by the author 26.11.2026: 1/2 wing guns and 4-7 racks under the wings, 3 chin turret.
        "panch": {
            "hardpoint_weapon_wing_left": {"xy": [200, 410], "pos": "unten", "low": True},
            "hardpoint_weapon_wing_right": {"xy": [484, 410], "pos": "unten", "low": True},
            "hardpoint_gimbal_mount": {"xy": [342, 75], "pos": "nase", "low": True},
            "hardpoint_missile_wing_left_outer": {"xy": [101, 590], "pos": "unten", "low": True},
            "hardpoint_missile_wing_left_inner": {"xy": [162, 500], "pos": "unten", "low": True},
            "hardpoint_missile_wing_right_outer": {"xy": [583, 590], "pos": "unten", "low": True},
            "hardpoint_missile_wing_right_inner": {"xy": [522, 500], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [342, 180]},
            "hardpoint_shield_generator_left": {"xy": [310, 420], "col": "L"},
            "hardpoint_power_plant": {"xy": [342, 520]},
            "hardpoint_cooler_left": {"xy": [310, 600], "col": "L"},
            "hardpoint_cooler_right": {"xy": [374, 600], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [342, 660]},
        },
    },
    "cutlass-red": {
        "short": "Drake Cutlass Red", "sil": cutlass_red,
        "anch": {},
        # Marked by the author 26.11.2026: 1/2 guns under the nose, 3/4 guns under the wings; no racks,
        # the top turret is a scanner without a weapon.
        "panch": {
            "hardpoint_Left_Body_Weapon": {"xy": [445, 70], "pos": "nase", "low": True},
            "hardpoint_Right_Body_Weapon": {"xy": [499, 70], "pos": "nase", "low": True},
            "hardpoint_Left_Wing_Weapon": {"xy": [310, 210], "pos": "unten", "low": True},
            "hardpoint_Right_Wing_Weapon": {"xy": [634, 210], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [472, 130]},
            "hardpoint_shield_generator_right": {"xy": [520, 560], "col": "R"},
            "hardpoint_cooler_left": {"xy": [400, 700], "col": "L"},
            "hardpoint_cooler_right": {"xy": [544, 700], "col": "R"},
            "hardpoint_power_plant": {"xy": [472, 800]},
            "hardpoint_quantum_drive": {"xy": [472, 950]},
        },
    },
    "reclaimer": {
        "short": "Aegis Reclaimer", "sil": reclaimer, "show_fixed": True,
        "anch": {},
        # Marked by the author 26.11.2026 (top view is the reference): 1 manned turret, 2/3 front, 4 top,
        # 5 bottom, 6/7 rear remote turrets, 8/9 salvage heads; point defence 11-13 top, 14-17 bottom in the
        # author's numbering (data without positions, all the same built-in M2C "Swarm").
        "panch": {
            "hardpoint_turret": {"xy": [412, 241], "pos": "oben"},
            "hardpoint_remote_turret_front_left": {"xy": [378, 120], "pos": "unten", "low": True},
            "hardpoint_remote_turret_front_right": {"xy": [446, 120], "pos": "unten", "low": True},
            "hardpoint_remote_turret_top": {"xy": [412, 734], "pos": "oben"},
            "hardpoint_remote_turret_bottom": {"xy": [412, 584], "pos": "unten", "low": True},
            "hardpoint_remote_turret_rear_left": {"xy": [324, 1027], "pos": "unten", "low": True},
            "hardpoint_remote_turret_rear_right": {"xy": [500, 1027], "pos": "unten", "low": True},
            "hardpoint_remote_turret_salvage_left": {"xy": [390, 163], "pos": "unten", "low": True},
            "hardpoint_remote_turret_salvage_right": {"xy": [434, 163], "pos": "unten", "low": True},
            "hardpoint_pdc_top_01": {"xy": [412, 1156], "pos": "oben"},
            "hardpoint_pdc_top_02": {"xy": [337, 394], "pos": "oben"},
            "hardpoint_pdc_top_03": {"xy": [487, 394], "pos": "oben"},
            "hardpoint_pdc_bottom_01": {"xy": [362, 205], "pos": "unten", "low": True},
            "hardpoint_pdc_bottom_02": {"xy": [462, 205], "pos": "unten", "low": True},
            "hardpoint_pdc_bottom_03": {"xy": [325, 813], "pos": "unten", "low": True},
            "hardpoint_pdc_bottom_04": {"xy": [499, 813], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [412, 330]},
            "hardpoint_shield_generator_01": {"xy": [412, 470]},
            "hardpoint_cooler_01": {"xy": [412, 660]},
            "hardpoint_quantum_drive": {"xy": [412, 900]},
        },
    },
    "nomad": {
        "short": "Consolidated Outland Nomad", "sil": nomad,
        "anch": {},
        # Marked by the author 09.12.2026: 1/2 guns on top amidships, 3 gun under the nose, 4/5 built-in racks
        # under the wings. The tractor remote turret (6) is not swappable in the data and gets no card.
        "panch": {
            "hardpoint_weapon_top_left": {"xy": [390, 580], "pos": "oben"},
            "hardpoint_weapon_top_right": {"xy": [460, 580], "pos": "oben"},
            "hardpoint_weapon_bottom": {"xy": [425, 65], "pos": "nase", "low": True},
            "hardpoint_missiles_wing_left": {"xy": [120, 390], "pos": "unten", "low": True},
            "hardpoint_missiles_wing_right": {"xy": [730, 390], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [425, 170]},
            "hardpoint_shield_generator_01": {"xy": [360, 310], "col": "L"},
            "hardpoint_shield_generator_02": {"xy": [490, 310], "col": "R"},
            "hardpoint_shield_generator_03": {"xy": [425, 370]},
            "hardpoint_cooler_left": {"xy": [340, 470], "col": "L"},
            "hardpoint_cooler_right": {"xy": [510, 470], "col": "R"},
            "hardpoint_power_plant": {"xy": [425, 510]},
            "hardpoint_quantum_drive": {"xy": [425, 850]},
        },
    },
    "crus-star-runner": {
        "short": "Crusader Mercury Star Runner", "sil": star_runner,
        "anch": {},
        # Marked by the author 09.12.2026: 1/2 nose guns in the fixed double mount under the nose (one port),
        # 3 top and 4 bottom turret, 5/6 left and 7/8 right racks side by side under the wings. Inner/outer
        # after the front view: 5 and 7 inner (pairs fitted alike); the top view writes "56" left to right.
        "panch": {
            "hardpoint_front_turret": {"xy": [560, 65], "pos": "nase", "low": True},
            "hardpoint_turret_top_seat": {"xy": [565, 760], "pos": "oben"},
            "hardpoint_turret_bottom_seat": {"xy": [565, 855], "pos": "unten", "low": True},
            "hardpoint_missilerack_left_01": {"xy": [295, 645], "pos": "unten", "low": True},
            "hardpoint_missilerack_left_02": {"xy": [245, 645], "pos": "unten", "low": True},
            "hardpoint_missilerack_right_01": {"xy": [845, 645], "pos": "unten", "low": True},
            "hardpoint_missilerack_right_02": {"xy": [895, 645], "pos": "unten", "low": True},
            "hardpoint_radar_pilot": {"xy": [560, 190]},
            "hardpoint_shield_generator_left": {"xy": [450, 540], "col": "L"},
            "hardpoint_cooler_left": {"xy": [410, 840], "col": "L"},
            "hardpoint_cooler_right": {"xy": [730, 840], "col": "R"},
            "hardpoint_power_plant_left": {"xy": [470, 990], "col": "L"},
            "hardpoint_power_plant_right": {"xy": [660, 990], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [565, 1140]},
        },
    },
    "misc-freelancer": {
        "short": "MISC Freelancer", "sil": freelancer,
        "anch": {},
        # Weapon points from the game data (09.12.2026): hardpoint positions of MISC_Freelancer.cga
        # (4.10.3), scaled by the length of the outline (30.8 px/m, nose y = 150, centre x = 1720).
        # Turret weapons sit at hardpoint_rear_turret (the turret's own file holds the guns).
        "panch": {
            "hardpoint_sidecannon_left": {"xy": [301, 489]},
            "hardpoint_sidecannon_right": {"xy": [539, 489]},
            "turret_left": {"xy": [420, 1004], "pos": "oben"},
            "turret_right": {"xy": [420, 1004], "pos": "oben"},
            "hardpoint_weapon_missilerack_left_wing_inner": {"xy": [137, 901], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_left_wing_outer": {"xy": [100, 944], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_right_wing_inner": {"xy": [703, 901], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_right_wing_outer": {"xy": [740, 944], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [420, 150]},
            "hardpoint_shield_generator": {"xy": [420, 600]},
            "hardpoint_shield_generator_02": {"xy": [370, 680], "col": "L"},
            "hardpoint_shield_generator_03": {"xy": [470, 680], "col": "R"},
            "hardpoint_cooler": {"xy": [370, 780], "col": "L"},
            "hardpoint_cooler_02": {"xy": [470, 780], "col": "R"},
            "hardpoint_powerplant_01": {"xy": [370, 880], "col": "L"},
            "hardpoint_powerplant_02": {"xy": [470, 880], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [420, 1100]},
        },
    },
    "misc-prospector": {
        "short": "MISC Prospector", "sil": prospector,
        "anch": {},
        # Marked by the author 09.12.2026: 1/2 guns under the nose, 3 mining laser on the arm under the nose.
        "panch": {
            "hardpoint_weapon_left": {"xy": [280, 100], "pos": "nase", "low": True},
            "hardpoint_weapon_right": {"xy": [464, 100], "pos": "nase", "low": True},
            "hardpoint_mining_laser": {"xy": [372, 52], "pos": "nase", "low": True},
            "hardpoint_radar": {"xy": [372, 200]},
            "hardpoint_shield_generator": {"xy": [372, 320]},
            "hardpoint_shield_generator_B": {"xy": [310, 360], "col": "L"},
            "hardpoint_shield_generator_C": {"xy": [434, 360], "col": "R"},
            "hardpoint_cooler": {"xy": [372, 500]},
            "hardpoint_power_plant": {"xy": [372, 900]},
            "hardpoint_quantum_drive": {"xy": [372, 1020]},
        },
    },
    "f7c-m-super-hornet-mk-ii": {
        "short": "Anvil F7C-M Super Hornet Mk II", "sil": super_hornet,
        "anch": {},
        # Points from the game data (09.12.2026): hardpoints of anvl_hornet_f7cm_mk2.cga and its ball turret
        # (4.10.3), scaled by the drawn length (40.0 px/m, nose y = 330, centre x = 1722). The screenshot shows
        # the wings swept back, so the wing guns sit at 2/3 of the drawn wing (2/3 of the half span in the data).
        # Quantum drive and power plant share a spot in the data and are drawn apart.
        "panch": {
            "hardpoint_weapon_nose": {"xy": [422, 165], "pos": "nase", "low": True},
            "hardpoint_weapon_left_wing": {"xy": [190, 560], "pos": "unten", "low": True},
            "hardpoint_weapon_right_wing": {"xy": [654, 560], "pos": "unten", "low": True},
            "hardpoint_weapon_center": {"xy": [422, 493], "pos": "oben"},
            "hardpoint_weapon_left": {"xy": [391, 498], "pos": "oben"},
            "hardpoint_weapon_right": {"xy": [453, 498], "pos": "oben"},
            "hardpoint_missile_rack_left": {"xy": [411, 500], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right": {"xy": [434, 500], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [442, 154]},
            "hardpoint_shield_generator_left": {"xy": [292, 474], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [552, 474], "col": "R"},
            "hardpoint_shield_generator_center": {"xy": [422, 368]},
            "hardpoint_cooler_left": {"xy": [332, 394], "col": "L"},
            "hardpoint_cooler_right": {"xy": [512, 394], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [422, 630]},
            "hardpoint_power_plant": {"xy": [422, 690]},
        },
    },
    "vanduul-scythe": {
        "short": "Vanduul Scythe", "sil": scythe, "show_fixed": True,
        "anch": {},
        # Points from the game data (09.12.2026): hardpoints of VNCL_Scythe.cga (4.10.3), scaled by the drawn
        # length (32.0 px/m, tip of the right wing y = 205, centre x = 1716). Guns and racks are built in.
        # Quantum drive and power plant share a spot in the data and are drawn apart.
        "panch": {
            "hardpoint_gun_nose_left": {"xy": [197, 470], "pos": "nase", "low": True},
            "hardpoint_gun_nose_right": {"xy": [235, 470], "pos": "nase", "low": True},
            "hardpoint_gun_wing_left": {"xy": [81, 554], "pos": "oben"},
            "hardpoint_gun_wing_right": {"xy": [481, 235], "pos": "unten", "low": True},
            "hardpoint_missile_rack_left": {"xy": [66, 645], "pos": "unten", "low": True},
            "hardpoint_missile_rack_right": {"xy": [547, 593], "pos": "oben"},
            "hardpoint_radar": {"xy": [216, 497]},
            "hardpoint_shield_generator": {"xy": [248, 665], "col": "R"},
            "hardpoint_shield_generator_02": {"xy": [184, 665], "col": "L"},
            "hardpoint_cooler_left": {"xy": [139, 733], "col": "L"},
            "hardpoint_cooler_right": {"xy": [342, 733], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [228, 740]},
            "hardpoint_powerplant_left": {"xy": [228, 800]},
        },
    },
    "misc-starfarer": {
        "short": "MISC Starfarer", "sil": starfarer,
        "anch": {},
        # Points from the game data (09.12.2026): hardpoints of MISC_Starfarer.cga (4.10.3), scaled by the drawn
        # length (9.59 px/m, nose y = 278, centre x = 1718). Turrets carry two guns each.
        "panch": {
            "hardpoint_sidecannon_left": {"xy": [188, 142], "pos": "nase", "low": True},
            "hardpoint_sidecannon_right": {"xy": [288, 142], "pos": "nase", "low": True},
            "hardpoint_front_turret": {"xy": [238, 321], "pos": "oben"},
            "hardpoint_rear_left_turret": {"xy": [157, 928], "pos": "oben"},
            "hardpoint_rear_right_turret": {"xy": [319, 928], "pos": "oben"},
            "hardpoint_radar": {"xy": [237, 80]},
            "hardpoint_cooler_left": {"xy": [56, 334], "col": "L"},
            "hardpoint_cooler_right": {"xy": [420, 334], "col": "R"},
            "hardpoint_shield_generator": {"xy": [238, 514]},
            "hardpoint_quantum_drive": {"xy": [241, 594]},
            "hardpoint_powerplant": {"xy": [289, 657]},
        },
    },
    "asgard": {
        "short": "Anvil Asgard", "sil": asgard, "show_fixed": True,
        "anch": {},
        # Points from the game data (09.12.2026): hardpoints of anvl_asgard.cga (4.10.3), 21.88 px/m. Turret guns
        # (pilot and bottom turret) spread +-0.8 m around the turret; coinciding components moved apart.
        "panch": {
            "hardpoint_left": {"xy": [423, 94], "pos": "nase"},
            "hardpoint_right": {"xy": [458, 94], "pos": "nase"},
            "hardpoint_weapon_left": {"xy": [422, 216], "pos": "unten", "low": True},
            "hardpoint_weapon_right": {"xy": [458, 216], "pos": "unten", "low": True},
            "hardpoint_weapon_top_right_1": {"xy": [338, 222], "pos": "oben"},
            "hardpoint_weapon_top_right_2": {"xy": [372, 222], "pos": "oben"},
            "hardpoint_weapon_top_left_2": {"xy": [508, 222], "pos": "oben"},
            "hardpoint_weapon_top_left_1": {"xy": [542, 222], "pos": "oben"},
            "hardpoint_turret_top": {"xy": [440, 507], "pos": "oben"},
            "hardpoint_turret_door_left": {"xy": [288, 464], "col": "L"},
            "hardpoint_turret_door_right": {"xy": [592, 464], "col": "R"},
            "hardpoint_powerplant_left": {"xy": [318, 293], "col": "L"},
            "hardpoint_powerplant_right": {"xy": [562, 292], "col": "R"},
            "hardpoint_shield_generator_left": {"xy": [291, 315], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [589, 314], "col": "R"},
            "hardpoint_cooler_left": {"xy": [318, 368], "col": "L"},
            "hardpoint_cooler_right": {"xy": [562, 368], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [440, 293]},
            "hardpoint_radar": {"xy": [575, 602], "col": "R"},
            "hardpoint_shield_generator_rear_left": {"xy": [577, 629], "col": "R"},
            "hardpoint_shield_generator_rear_right": {"xy": [577, 665], "col": "R"},
            "hardpoint_cooler_rear": {"xy": [303, 665], "col": "L"},
        },
    },
    "corsair": {
        "short": "Drake Corsair", "sil": corsair,
        "anch": {},
        # Points from the game data (18.12.2026): hardpoints of DRAK_Corsair.cga (4.10.3), 16.6 px/m, nose y = 318,
        # centre x = 1703, hull turned by about 1.6 degrees. The wings stand folded up and look far wider from
        # above, so the wing mounts sit along the drawn wing at their share of the wing length in the data.
        # Power plant and cooler B share a spot in the data and are drawn apart.
        "panch": {
            "hardpoint_chin_weapon_left": {"xy": [562, 118], "pos": "nase", "low": True},
            "hardpoint_chin_weapon_right": {"xy": [648, 118], "pos": "nase", "low": True},
            "hardpoint_cheek_weapon_left": {"xy": [532, 107], "pos": "nase", "low": True},
            "hardpoint_cheek_weapon_right": {"xy": [677, 107], "pos": "nase", "low": True},
            "hardpoint_manned_turret_left": {"xy": [540, 238], "pos": "oben"},
            "hardpoint_manned_turret_right": {"xy": [711, 238], "pos": "oben"},
            "hardpoint_tail_turret": {"xy": [622, 746], "pos": "oben"},
            "hardpoint_weapon_wing_top": {"xy": [242, 609], "pos": "oben"},
            "hardpoint_weapon_wing_bottom": {"xy": [263, 658], "pos": "unten", "low": True},
            "hardpoint_wing_right_missile_mount_a": {"xy": [896, 574], "pos": "oben"},
            "hardpoint_wing_right_missile_mount_b": {"xy": [961, 585], "pos": "oben"},
            "hardpoint_wing_right_missile_mount_c": {"xy": [1030, 596], "pos": "oben"},
            "hardpoint_wing_right_missile_mount_d": {"xy": [1094, 607], "pos": "oben"},
            "hardpoint_radar": {"xy": [652, 155], "col": "R"},
            "hardpoint_power_plant_a": {"xy": [538, 713], "col": "L"},
            "hardpoint_cooler_a": {"xy": [539, 744], "col": "L"},
            "hardpoint_shield_generator_a": {"xy": [717, 728], "col": "R"},
            "hardpoint_power_plant_b": {"xy": [564, 498], "col": "L"},
            "hardpoint_cooler_b": {"xy": [563, 472], "col": "L"},
            "hardpoint_quantum_drive": {"xy": [680, 451], "col": "R"},
        },
    },
    "avenger-titan": {
        "short": "Aegis Avenger Titan", "sil": avenger,
        "anch": {},
        # Points from the game data (18.12.2026): hardpoints of AEGS_Avenger.cga (4.10.3), 39.2 px/m, nose
        # y = 395, centre x = 1720. The quantum drive is moved 1.2 m back from the power plant.
        "panch": {
            "hardpoint_weapon_class2_nose": {"xy": [390, 86], "pos": "nase", "low": True},
            "hardpoint_weapon_gun_class1_left_wing": {"xy": [247, 513], "pos": "unten", "low": True},
            "hardpoint_weapon_gun_class1_right_wing": {"xy": [533, 513], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_left_wing": {"xy": [172, 630], "pos": "unten", "low": True},
            "hardpoint_weapon_missilerack_right_wing": {"xy": [608, 630], "pos": "unten", "low": True},
            "hardpoint_radar": {"xy": [390, 68]},
            "hardpoint_power_plant": {"xy": [390, 579]},
            "hardpoint_cooler_left": {"xy": [293, 582], "col": "L"},
            "hardpoint_cooler_right": {"xy": [487, 582], "col": "R"},
            "hardpoint_shield_generator_left": {"xy": [252, 619], "col": "L"},
            "hardpoint_shield_generator_right": {"xy": [528, 619], "col": "R"},
            "hardpoint_quantum_drive": {"xy": [390, 679]},
        },
    },
    "m60": {
        "short": "Origin M60", "sil": m60,
        "anch": {},
        # Points from the game data (19.12.2026): hardpoints of orig_m60.cga (5.0.0), 86.6 px/m, nose y = 335,
        # centre x = 1716. Power plant and coolers share a spot in the data and are drawn 0.45 m apart.
        "panch": {
            "hardpoint_weapon_left_wing_outer": {"xy": [149, 685], "pos": "unten"},
            "hardpoint_weapon_gun_class1_left_wing": {"xy": [209, 711], "pos": "unten"},
            "hardpoint_weapon_missilerack_left": {"xy": [276, 744], "pos": "unten"},
            "hardpoint_weapon_missilerack_right": {"xy": [696, 744], "pos": "unten"},
            "hardpoint_weapon_gun_class1_right_wing": {"xy": [763, 711], "pos": "unten"},
            "hardpoint_weapon_right_wing_outer": {"xy": [823, 685], "pos": "unten"},
            "hardpoint_radar": {"xy": [517, 217]},
            "hardpoint_power_plant": {"xy": [486, 735]},
            "hardpoint_cooler_left": {"xy": [441, 687], "col": "L"},
            "hardpoint_cooler_right": {"xy": [531, 687], "col": "R"},
            "hardpoint_shield_generator": {"xy": [608, 747]},
            "hardpoint_quantum_drive": {"xy": [486, 630]},
        },
    },
}


def _variant(base: str, short: str, drop: tuple = (), add: dict | None = None, **over) -> dict:
    """Entry of a variant that shares hull and top view with ``base``.

    Args:
        base: Slug of the ship already marked.
        short: Display name of the variant.
        drop: Ports of the base the variant does not have.
        add: Port positions only the variant has, or that sit elsewhere on it.
        **over: Other keys to replace (``extra``, ``siblings`` …).

    Returns:
        The variant's entry; picture and silhouette are those of the base.
    """
    cfg = {**SHIPS[base], "short": short, "img": SHIPS[base].get("img", base)}
    cfg["panch"] = {k: v for k, v in SHIPS[base]["panch"].items() if k not in drop} | (add or {})
    return cfg | over


# Variants on the hull of a ship already marked (09.12.2026). Same top view and same port names as the
# base: checked against the hardpoint positions in the game data (4.10.3). Variants with another hull
# (F7A/F7C-M Mk II, Freelancer MAX, Cutlass Black/Blue/Steel) wait for their own top screenshots.
SHIPS.update({
    "f7c-r-hornet-tracker-mk-ii": _variant("f7c-hornet-mk-ii", "Anvil F7C-R Hornet Tracker Mk II"),
    "f7c-s-hornet-ghost-mk-ii": _variant("f7c-hornet-mk-ii", "Anvil F7C-S Hornet Ghost Mk II"),
    "f8c-lightning-executive-edition": _variant("f8c-lightning", "Anvil F8C Lightning Executive Edition"),
    # Teach's Specials: hull and ports of the base ship, only other stock parts.
    "mole-teachs-special": _variant("mole", "Argo MOLE Teach's Special"),
    "reclaimer-teachs-special": _variant("reclaimer", "Aegis Reclaimer Teach's Special"),
    "nomad-teachs-special": _variant("nomad", "Consolidated Outland Nomad Teach's Special"),
    "vulture-teachs-special": _variant("vulture", "Drake Vulture Teach's Special"),
    "misc-starfarer-teachs-special": _variant("misc-starfarer", "MISC Starfarer Teach's Special"),
    # Avenger variants: same AEGS_Avenger.cga and the same ports as the Titan (18.12.2026).
    "avenger-stalker": _variant("avenger-titan", "Aegis Avenger Stalker"),
    "avenger-warlock": _variant("avenger-titan", "Aegis Avenger Warlock"),
    "avenger-titan-renegade": _variant("avenger-titan", "Aegis Avenger Titan Renegade"),
    "c8-pisces": _variant("c8x-pisces-expedition", "Anvil C8 Pisces",
                          drop=("hardpoint_weapon_gun_wing_left", "hardpoint_weapon_gun_wing_right")),
    # Freelancer MIS: two launchers on top of the hull (MISC_Freelancer_MIS.cga, same scale as the base).
    "misc-freelancer-mis": _variant("misc-freelancer", "MISC Freelancer MIS", add={
        "hardpoint_weapon_missilelauncher_left": {"xy": [374, 681], "pos": "oben"},
        "hardpoint_weapon_missilelauncher_right": {"xy": [466, 681], "pos": "oben"},
    }),
    # Freelancer DUR: no inner racks, instead one behind each outer rack (MISC_Freelancer_DUR.cga).
    "misc-freelancer-dur": _variant("misc-freelancer", "MISC Freelancer DUR",
        drop=("hardpoint_weapon_missilerack_left_wing_inner", "hardpoint_weapon_missilerack_right_wing_inner"),
        add={"hardpoint_weapon_missilerack_left_wing_outer_back": {"xy": [100, 1067], "pos": "unten", "low": True},
             "hardpoint_weapon_missilerack_right_wing_outer_back": {"xy": [740, 1067], "pos": "unten", "low": True}}),
    # Vanguard Hoplite: no rear racks (AEGS_Vanguard_Hoplite.cga; nose, turret and inner racks as the Warden).
    "vanguard-hoplite": _variant("vanguard-warden", "Aegis Vanguard Hoplite",
                                 drop=("hardpoint_weapon_missilerack_left_rear", "hardpoint_weapon_missilerack_right_rear")),
    # Vanguard Harbinger: one turret gun less, a bomb bay launcher right of the centre line under the hull
    # (AEGS_Vanguard.cga: x +2.4 m, between turret and rear racks; placed relative to the marked racks).
    "vanguard-harbinger": _variant("vanguard-warden", "Aegis Vanguard Harbinger", drop=("turret_right",), add={
        "hardpoint_weapon_missilelauncher": {"xy": [727, 455], "pos": "unten", "low": True},
    }),
    # Vanguard Sentinel: a second power plant, in the data the right twin of the middle one.
    "vanguard-sentinel": _variant("vanguard-warden", "Aegis Vanguard Sentinel", add={
        "hardpoint_powerplant_middle": {"xy": [560, 730], "col": "L"},
        "hardpoint_powerplant_rear": {"xy": [640, 730], "col": "R"},
    }),
    # Starfarer Gemini: same hull (one .cga); a built-in missile launcher S6 at the fuel intake under the nose.
    "misc-starfarer-gemini": _variant("misc-starfarer", "MISC Starfarer Gemini", show_fixed=True, add={
        "hardpoint_fuel_intake": {"xy": [238, 57], "pos": "nase", "low": True},
    }),
})
