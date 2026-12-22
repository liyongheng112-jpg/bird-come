---
name: webmr-bird-character
description: 可跨 AI 助手使用的鸟类建模、绑定与骨骼动画工作流。结合 Blender 和 Python 制作、修复和验证角色。适用于任意鸟种、雏鸟或成鸟、写实或风格化设计，包括不能飞的鸟。可从参考图、静态网格、已有绑定或多种格式的资产开始，处理羽翼和鳍状翼、喙、眨眼、足趾、游泳、行走、飞行、动作衔接及游戏、影视与网页交付。按目标选择 .blend、FBX、glTF、GLB、USD、Alembic、OBJ 等格式。 Use Bird Come for bird modeling, rigging, blinking, animation and multi-format delivery in Blender.
---

# 鸟来-Bird Come-鸟类骨骼动画生成

[English](SKILL.en.md) — For English requests, follow the English instructions and templates linked here.

## 使用环境

可由支持技能的 Agent 读取，也可作为对话助手的制作指南或人工操作手册。按当前工具的权限选择直接执行或提供本地可运行步骤。未实际运行时明确标注。随附 Blender 脚本依赖 bpy，GLB 清点器只读 GLB。

## 先判断从哪里开始

- 只问方案就回答方案。续作先读角色卡、最新手调工程和当前验收项，保留已确认的比例、动作取舍与节奏。新角色在用户工作区建立唯一总目录，版本放内部。
- 核对可用的 Blender、Python、导出器和目标播放器。只有图片时先提供分件建议、缺失视图和动作草案。用户要制作时，可按授权在 Blender 建代理体或接收外部建模结果。未取得网格前不声称已完成绑定。
- 有模型先在副本中检查单位、朝向、材质、拓扑和骨架。已有绑定先列出骨名、约束、动作槽、驱动和形态键，保留已有控制器。修局部问题时只改必要部分。不要运行陌生工程内嵌的自动脚本。
- 先用[形态和运动选择表](references/species.md)识别体型、年龄、运动环境、主要接触点和特殊部件。根据用户素材调整，可混用多组。只有影响制作的关键歧义才集中询问。

## 制作与审批

1. 在角色卡记录长度基准、坐标、输入授权及目标平台。按[装配与绑定](references/model.md)选择分件。优先生成可复用的 Blender Python 脚本，将对象名、方向、种子、关节和输出目录放进角色配置。每个阶段保留可编辑母版，避免覆盖手调版。
2. 先试最难的姿态。按运动方式选收翼、抓枝、游水、长颈俯身或奔跑。查看[常见返工](references/fixes.md)。默认按[六段眼睑](references/blink.md)在各个动作中加入眨眼，沿用用户明确指定的例外。
3. 正式动画前列出建议保留、可选、跳过的动作，写明用途、起止姿态、循环或单次、接触和位移归属。在对话中请用户一次确认，已有明确清单就直接沿用。确认后整批制作并统一验收，用户要求逐项时再分步。清单确认与成片通过分别记录。
4. 按[动作与位移](references/animation.md)独立命名 Action，按[目标格式](references/formats.md)和用户要求合并或分段交付。网页项目可默认合入一个 GLB。提供单段和连播预览，检查跨动作复位。优先复用现有预览器，缺少运行环境则说明实际测试范围。
5. 按[导出与回归](references/export.md)核验。保留兼容版。未经授权不减面、降低分辨率或降采样。局部改动检查受影响的片段和接点，共享骨架、绑定、导出或压缩变化则复核全库。性能测试按需执行。
6. 更新角色卡入口、动作表、阶段验收。交付时说明结果、未验证部分与风险。用户指定运行目录时，保留原件，复制最终运行文件及必要依赖并比对 SHA-256。不要把个人工程或绝对路径写进公共技能。历史项目经验见[朱鹮案例](references/ibis.md)。

## 随附工具

将 SKILL_DIR 替换为本技能目录。Python 3.9+，标准库即可。输出始终放在项目目录。

~~~sh
python "SKILL_DIR/scripts/init_project.py" "角色名" --parent "已有工作区"
python "SKILL_DIR/scripts/glb_inventory.py" "模型.glb"
blender --background --factory-startup --disable-autoexec "工程.blend" --python-exit-code 1 --python "SKILL_DIR/scripts/blender_audit.py"
~~~

已有可直控骨架时，复制[观察样例](assets/look.json)，调整骨架和骨名，使用 [pose_clip.py](scripts/pose_clip.py) 在工程副本制作动作。命令与工程检查相同，改用该脚本并在末尾加 `-- "配置.json" "新副本.blend"`。所有姿态使用同一组局部 XYZ 角度，单位为度。需要已有 Blink 驱动，若只试旋转可省略 blink_bone。工具会重置副本姿态和关闭骨架 NLA 叠加。初始化拒绝覆盖。清点与工程检查只读，报告不能替代实际播放或艺术验收。
