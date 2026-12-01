# -*- coding: utf-8 -*-
"""taishi — 太始·形之始 (Form-Begin stage of the Taixuan cosmological sequence)

道统语义：太始者，形之始也。气已动而成形，形立而后质备。
工程语义：以整数格点多边形承载「形」的最小确定性对象——
         精确面积（鞋带公式，整数运算零误差）、周长、形心；
         规范形（平移/旋转/镜像不变的最小表示）出具 sha256 指纹：
         同形同指纹，一字之改指纹必变，篡改现形。

仅依赖标准库。
"""

from __future__ import annotations

import hashlib
import json
import math

__all__ = ["Taishi", "TamperError"]


class TamperError(Exception):
    """形指纹不符（篡改现形）时抛出。"""


def _dihedral(points: list[tuple[int, int]], k: int) -> list[tuple[int, int]]:
    """8 个正交格点变换（4 旋转 × 2 镜像），k 取 0..7。"""
    table = [
        lambda x, y: (x, y), lambda x, y: (-y, x),
        lambda x, y: (-x, -y), lambda x, y: (y, -x),
        lambda x, y: (x, -y), lambda x, y: (-y, -x),
        lambda x, y: (-x, y), lambda x, y: (y, x),
    ]
    return [table[k](x, y) for x, y in points]


class Taishi:
    """太始形：整数格点多边形及其规范形指纹。"""

    def __init__(self, vertices):
        pts = [(int(x), int(y)) for x, y in vertices]
        if len(pts) < 3:
            raise ValueError("形至少需要 3 个顶点")
        if any(x != x0 or y != y0 for (x, y), (x0, y0) in zip(pts, vertices)):
            raise ValueError("顶点坐标须为整数")
        if len(set(pts)) != len(pts):
            raise ValueError("顶点不得重复")
        if self._area2(pts) == 0:
            raise ValueError("顶点共线，不构成形")
        self.vertices: tuple[tuple[int, int], ...] = tuple(pts)

    # ---------- 精确量 ----------

    @staticmethod
    def _area2(pts: list[tuple[int, int]]) -> int:
        """鞋带公式：有向面积的 2 倍（整数，零误差）。"""
        s = 0
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            s += x1 * y2 - x2 * y1
        return s

    def area2(self) -> int:
        return abs(self._area2(list(self.vertices)))

    def area(self) -> float:
        return self.area2() / 2.0

    def perimeter(self) -> float:
        n = len(self.vertices)
        return sum(
            math.hypot(self.vertices[i][0] - self.vertices[(i + 1) % n][0],
                       self.vertices[i][1] - self.vertices[(i + 1) % n][1])
            for i in range(n)
        )

    def centroid(self) -> tuple[float, float]:
        """多边形形心（面积加权）；退化时抛 ValueError。"""
        pts = list(self.vertices)
        a2 = self._area2(pts)
        if a2 == 0:
            raise ValueError("退化形无面积形心")
        cx = cy = 0
        n = len(pts)
        for i in range(n):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % n]
            cross = x1 * y2 - x2 * y1
            cx += (x1 + x2) * cross
            cy += (y1 + y2) * cross
        return (cx / (3 * a2), cy / (3 * a2))

    # ---------- 变换与规范形 ----------

    def translate(self, dx: int, dy: int) -> "Taishi":
        return Taishi([(x + dx, y + dy) for x, y in self.vertices])

    def canonical(self) -> tuple[tuple[int, int], ...]:
        """规范形：平移归零后取 8 变换×循环起点中的最小表示——
        平移、旋转、镜像不改变规范形。"""
        pts = [(x, y) for x, y in self.vertices]
        mx, my = min(x for x, _ in pts), min(y for _, y in pts)
        pts = [(x - mx, y - my) for x, y in pts]
        best: tuple[tuple[int, int], ...] | None = None
        for k in range(8):
            t = _dihedral(pts, k)
            # 变换后重新归零，保证各变换可比
            mx2, my2 = min(x for x, _ in t), min(y for _, y in t)
            t = [(x - mx2, y - my2) for x, y in t]
            tmin = min(t)
            for start in range(len(t)):
                if t[start] != tmin:
                    continue
                rot = tuple(t[start:] + t[:start])
                if best is None or rot < best:
                    best = rot
        assert best is not None
        return best

    def congruent(self, other: "Taishi") -> bool:
        """全等判定：规范形相同即为全等（允许平移/旋转/镜像）。"""
        return self.canonical() == other.canonical()

    # ---------- 封印与核验 ----------

    def fingerprint(self) -> str:
        """规范形指纹：同形同指纹，任一顶点被篡改指纹必变。"""
        canonical = json.dumps(self.canonical(), separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def seal(self) -> tuple[tuple[tuple[int, int], ...], str]:
        return self.canonical(), self.fingerprint()

    def verify(self, fingerprint: str) -> bool:
        """核验形指纹：一致为 True，被篡改则现形为 False。"""
        return self.fingerprint() == fingerprint

    def verify_shape(self, fingerprint: str) -> tuple[tuple[int, int], ...]:
        """核验本形：指纹不符即抛 TamperError（篡改现形）。"""
        if not self.verify(fingerprint):
            raise TamperError("形指纹不符，篡改现形")
        return self.canonical()
