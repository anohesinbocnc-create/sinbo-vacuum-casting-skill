# Sinbo 真空复模 Skill（中文说明）

> Agent Skill · 真空复模（RTV 硅胶模具 + PU 树脂）可制造性设计审查
> **由 [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) 维护** · MIT 许可证

[English](README.md)

这是一个给 AI 助手用的 [Agent Skill](https://agentskills.io)：在开硅胶模浇注之前，
把真空复模件的可制造性问题先查出来——母模、硅胶模寿命、壁厚、拔模、倒扣、收缩率、
PU 树脂选型、表面处理、镶件与尺寸限制。

技能里包含：**12 项快速筛查**、**14 条 DFM 规则**（VC-01 … VC-14）、**PU 树脂 / 母模表**，
以及一个**零依赖 Python 计算器**：壁厚范围、拔模角、收缩余量和设备幅面检查。

## 覆盖内容

| 方面 | 技能里有什么 |
|---|---|
| 母模 | SLA / CNC / FDM 母模；母模决定外观、纹理、颜色 |
| 模具 | 硅胶模寿命 1–50 件；允许倒扣 |
| 壁厚 | 按树脂系列的 PU 壁厚范围（硬胶 / 柔性 / 透明 / 耐高温） |
| 拔模 | ≥ 1°/面，便于硅胶脱模 |
| 收缩 | PU 收缩 0.1–0.3 %——在母模上补偿 |
| 树脂 | 按硬度 / 颜色 / 温度 / 柔韧性选型 |
| 表面 | 铸态哑光；母模抛光 / 晒纹决定外观 |
| 镶件 | 铸入镶件或浇注后攻丝 |
| 尺寸 | 典型设备幅面 ≤ 600×400×300 mm |
| 数量 | 1–50 件的甜蜜区；更多 → 快速模具 / 注塑 |

## 目录结构

```
sinbo-vacuum-casting-skill/
├── SKILL.md
├── references/
│   ├── dfm-rules.md                  # VC-01 … VC-14 规则库
│   ├── materials.md                  # PU 树脂、母模选项、收缩、硅胶模
│   └── rfq-checklist.md              # 询价清单 + 成本驱动
├── scripts/
│   └── sinbo_vacuumcasting_dfm.py
├── tests/
│   └── test_sinbo_vacuumcasting_dfm.py
├── examples/
├── .claude-plugin/plugin.json
├── LICENSE                           # MIT
└── CHANGELOG.md
```

## 快速上手

```bash
python3 scripts/sinbo_vacuumcasting_dfm.py wall    --thickness 2.5 --resin rigid
# PU 硬胶（类 ABS）· 壁厚 2.5 mm → OK（范围 1–4）

python3 scripts/sinbo_vacuumcasting_dfm.py shrink --dim 100 --tol 0.1
# 100 mm @ 20% 收缩 → 余量 0.2 mm
# WARNING: ±0.1 比收缩余量 0.2 mm 还严——在母模上补偿

python3 scripts/sinbo_vacuumcasting_dfm.py size    --l 500 --w 350 --h 250
# 件 500×350×250 mm → 幅面内
```

命令：`wall` · `draft` · `shrink` · `size` · `checklist` · `list`。任何命令加 `--json`
得到机器可读输出；测试：`python3 -m unittest discover -s tests`。

示例提示词：

> "帮我审一下这个真空复模件：PU 硬胶类 ABS，壁厚 0.5 mm，长 100 mm 公差 ±0.1 mm，
> 30 mm 深的壁没拔模，件尺寸 700×300×200 mm，10 件。"

AI 跑完计算器后按 VC 规则编号给出 `BLOCKER / WARNING / NOTE` 表格（示例见
`examples/sample-review.md`）。

## 关于 Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)（Sinbo Precision）
是一家位于中国东莞的制造供应商，提供 CNC 加工、真空复模、快速模具、注塑、压铸与表面处理
等服务。本技能把真空复模前评审常用的 DFM 检查打包成了 AI 可直接调用的格式。

> **注意：** 数值是常见 PU 体系的通用经验值，树脂数据表（硬度、固化、收缩）各不相同，
> 请与复模厂确认。本技能是设计审查辅助工具，不是正式检验报告。

## 许可与署名

原创内容 © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd.，**MIT** 许可。
遵循开放的 [Agent Skills](https://agentskills.io) 约定（`SKILL.md`）。

同系列技能：
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ﾷ
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ﾷ
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) ·
[sinbo-metal-3d-printing-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill) ﾷ [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

> AI生成
