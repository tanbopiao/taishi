# taishi
> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Taishi - Form-Begin stage of the Taixuan cosmological sequence | Ω0 sub infinity sub Omega

## 定名语义
太始，形之始也：气已动而成形，形立而后质备。
Taishi - Form-Begin：以整数格点多边形承载「形」的最小确定性对象，形可量、可辨、可封印。

## 定名语义与工程映射

| 道统语义 | 工程语义 |
|---|---|
| 形之始 | 整数格点多边形，`Taishi(vertices)` |
| 形可量 | 精确面积（鞋带整数零误差）/周长/形心，`area` / `perimeter` / `centroid` |
| 形不移 | 平移变换，`translate` |
| 万形归一 | 规范形（平移/旋转/镜像不变最小表示），`canonical` |
| 形可辨 | 全等判定，`congruent` |
| 形指纹 | 规范形 sha256 封印，`seal` / `fingerprint` / `verify` |
| 篡改现形 | 指纹不符即 `TamperError`，`verify_shape` |

## 快速开始

```bash
python -m unittest discover -v   # 12 测全绿
python taishi_cli.py self        # 六断言自检
python taishi_cli.py demo        # 演示
python examples/demo.py          # 路径自举示例
```

```python
from taishi import Taishi
a = Taishi([(0, 0), (4, 0), (4, 4), (0, 4)])
canon, fp = a.seal()             # 规范形 + 指纹封印
assert a.congruent(a.translate(7, -3))  # 平移不改形
assert a.verify(fp)              # 核验通过；篡改即现形
```

## 六件套清单

| 件 | 文件 |
|---|---|
| 核心 | `taishi.py` |
| 测试 | `test_taishi.py`（12 例） |
| CLI | `taishi_cli.py`（self 六断言 + demo） |
| 示例 | `examples/demo.py` |
| 回归 | `tests/regression.md`（R1–R3） |
| 说明 | `README.md`（本文件） |

## Usage

无需安装，仅依赖 Python 标准库；克隆后按「快速开始」验证即可。

## 保存价值与利用方案

价值：太始仓以最小完备方式固化「精确形量—规范形归一—指纹封印」闭环，
整数运算全程零浮点误差，是体系内「确定性几何对象＋防篡改核验」的基准件。
利用：①格点规范形算法可复用于版式/布局比对与图纸完整性核验；
②与 taichu（振荡谱）、hunlun（封装）同谱系，构成确定性封印家族的几何分支；
③形量精确性可作为其他几何仓回归测试的对照基准。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taishi?**
taishi (taishi) — 太始，形之始也：气已动而成形，形立而后质备。 Taishi - Form-Begin：以整数格点多边形承载「形」的最小确定性对象，形可量、可辨、可封印。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python -m unittest discover -v   # 12 测全绿
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
