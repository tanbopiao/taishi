# -*- coding: utf-8 -*-
"""taishi_cli — 太始形命令行：self 自检 6 断言 + demo 演示。

用法：
    python taishi_cli.py self   # 六断言自检
    python taishi_cli.py demo   # 演示：形量→规范形→全等→篡改现形
"""

import sys

from taishi import TamperError, Taishi

SQUARE = [(0, 0), (4, 0), (4, 4), (0, 4)]


def self_test() -> int:
    checks: list[tuple[str, bool]] = []
    a = Taishi(SQUARE)

    # 1. 精确形量：面积 16、周长 16、形心 (2,2)
    cx, cy = a.centroid()
    checks.append(("精确形量", a.area() == 16.0 and a.perimeter() == 16.0
                   and abs(cx - 2.0) < 1e-9 and abs(cy - 2.0) < 1e-9))

    # 2. 平移不变：平移后指纹不变
    checks.append(("平移指纹不变", a.fingerprint() == a.translate(7, -3).fingerprint()))

    # 3. 旋转与镜像全等：规范形判定为全等
    rot = Taishi([(0, 0), (0, 4), (-4, 4), (-4, 0)])
    refl = Taishi([(0, 0), (0, 4), (4, 4), (4, 0)])
    checks.append(("旋转镜像全等", a.congruent(rot) and a.congruent(refl)))

    # 4. 异形不全等：三角形与正方形规范形不同
    checks.append(("异形不全等", not a.congruent(Taishi([(0, 0), (2, 0), (0, 2)]))))

    # 5. 篡改现形：动一个顶点，verify 现形为 False 且抛 TamperError
    tampered = Taishi([(0, 0), (4, 0), (4, 4), (1, 4)])
    _, fp = a.seal()
    raised = False
    try:
        tampered.verify_shape(fp)
    except TamperError:
        raised = True
    checks.append(("篡改现形", tampered.verify(fp) is False and raised))

    # 6. 指纹 64 位十六进制且同形同指纹
    checks.append(("指纹稳定且64位", len(fp) == 64 and fp == Taishi(SQUARE).fingerprint()))

    all_ok = True
    for name, ok in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}")
        all_ok = all_ok and ok
    print(f"self: {sum(ok for _, ok in checks)}/{len(checks)} assertions passed")
    return 0 if all_ok else 1


def demo() -> int:
    a = Taishi(SQUARE)
    canon, fp = a.seal()
    print(f"正方形 4×4：面积 {a.area()}，周长 {a.perimeter()}，形心 {a.centroid()}")
    print(f"规范形 {canon}，指纹 {fp[:16]}…")
    print(f"旋转 90° 后仍全等：{a.congruent(Taishi([(0, 0), (0, 4), (-4, 4), (-4, 0)]))}")
    tampered = Taishi([(0, 0), (4, 0), (4, 4), (1, 4)])
    try:
        tampered.verify_shape(fp)
    except TamperError as e:
        print(f"动一个顶点 → {e}")
    return 0


def main() -> int:
    cmd = sys.argv[1] if len(sys.argv) > 1 else "self"
    if cmd == "self":
        return self_test()
    if cmd == "demo":
        return demo()
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
