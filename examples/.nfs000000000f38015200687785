# -*- coding: utf-8 -*-
"""taishi 示例：路径自举，直接运行即可演示形量→规范形→全等→篡改现形。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taishi import TamperError, Taishi  # noqa: E402


def main() -> int:
    a = Taishi([(0, 0), (4, 0), (4, 4), (0, 4)])
    canon, fp = a.seal()
    print(f"正方形 4×4：面积 {a.area()}，周长 {a.perimeter()}，形心 {a.centroid()}")
    print(f"规范形 {canon}，指纹 {fp[:16]}…")

    moved = a.translate(100, -50)
    print(f"平移 (100,-50) 后指纹不变：{moved.fingerprint() == fp}")

    tampered = Taishi([(0, 0), (4, 0), (4, 4), (1, 4)])
    try:
        tampered.verify_shape(fp)
    except TamperError as e:
        print(f"篡改现形：{e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
