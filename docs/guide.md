# 使用手册

[English](guide.en.md)

## 1 · 选择使用方式

- **支持 SKILL.md 的 Agent**　下载并解压仓库，把完整的 webmr-bird-character 文件夹放进该工具指定的技能目录。保留 scripts、assets 和 references 的相对位置。按工具自己的语法调用。
- **通用对话助手**　上传或粘贴 [SKILL.md](../webmr-bird-character/SKILL.md) 和本阶段相关的参考文件。提示它“按 Bird Come 的流程检查我提供的素材，先列可行方案和所需工具”。没有本地文件执行权限时，可让助手写脚本，由你检查后在本地运行。
- **手动使用**　跟随[形态选择表](../webmr-bird-character/references/species.md)和[装配指南](../webmr-bird-character/references/model.md)操作。第 3 节和第 4 节的命令可独立运行。

### Codex 安装示例

准备一个支持本地技能的 Codex 环境。下载仓库 ZIP 并解压，复制其中的 `webmr-bird-character` 文件夹，确保 SKILL.md 在它的第一层。个人安装位置通常是 `~/.codex/skills/webmr-bird-character`。若配置了其他 CODEX_HOME，改用那个目录。已有同名技能请先备份，避免嵌套复制。

在仓库根目录任选一组命令。也可以用文件管理器复制。

**Windows PowerShell**

~~~powershell
$dest = Join-Path $HOME ".codex/skills/webmr-bird-character"
if (Test-Path $dest) { throw "同名技能已存在，请先备份" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./webmr-bird-character $dest
~~~

**macOS / Linux**

~~~sh
mkdir -p "$HOME/.codex/skills"
test ! -e "$HOME/.codex/skills/webmr-bird-character" && cp -R webmr-bird-character "$HOME/.codex/skills/"
~~~

打开新会话，输入 `$webmr-bird-character`。界面显示名为「鸟来-Bird Come-鸟类骨骼动画生成」。若未识别，检查文件夹层级和技能目录。

## 2 · 第一次对话

下面以 Codex 和网页项目举例。其他工具可将调用标识换成“按 Bird Come 技能执行”。请注明目标软件、版本、格式和要保留的内容。参见[交付格式选择表](../webmr-bird-character/references/formats.md)。

~~~text
源文件是 parrot.fbx 和 textures/，目标是游戏引擎。
请保留骨名和原地位移，输出一份可编辑 .blend 和按动作拆分的 FBX。
在目标引擎里检查抓枝与眨眼。如果无法运行引擎，请列出未验证项。
~~~

准备[输入文件](inputs.md)，在个人工作区发出请求。没有模型也可以先讨论分件。

~~~text
使用 $webmr-bird-character。参考图放在 refs/，源模型是 bird.blend。
先检查眼睛、喙、翼根和足趾。它是一只要停在树枝上的成年小鸟。
先给动作建议和缺失文件清单，保留模型原件。
~~~

看完建议后，可以一次决定整个范围。

~~~text
保留待机、回头、抓枝、展翅和飞走，加入眨眼。不要地面行走。
请整批制作，站枝到飞走能连续播放，前移由根骨承担。
最终要 .blend、一个 GLB 和可逐段检查的网页预览。
~~~

如果已经有批准的动作表，直接提供它。要逐项确认时注明“每完成一项等我确认”。续作时指定最新手调版和不能改的部分。

## 3 · 单独使用工具

以下命令在仓库根目录运行。将引号里的示例文件替换为自己的路径。Python 工具仅需 Python 3.9+ 标准库。Blender 工具需要本机 Blender，可把 blender 替换成完整可执行路径。验证环境为 Blender 5.3.1。

~~~sh
python webmr-bird-character/scripts/init_project.py "枝头小鸟" --parent "."
python webmr-bird-character/scripts/glb_inventory.py "bird.glb"
blender -b --factory-startup --disable-autoexec "bird.blend" --python-exit-code 1 -P webmr-bird-character/scripts/blender_audit.py
~~~

第一条生成角色卡、部件清单、动作表和阶段验收表，拒绝同名覆盖。第二条输出文件指纹、动作时长、权重通道数、几何与扩展声明，不解码。第三条打印以 BIRD_COME_AUDIT 开头的 JSON，包含骨架、形态键、网格权重和可能缺失的贴图。特殊蒙皮或约束需要人工复核。仅使用可信工程。

## 4 · 制作可编辑的观察动作

复制 [look.json](../webmr-bird-character/assets/look.json) 到工作区，用工程检查结果和姿态模式核对名称。将 rig 改为骨架对象名，把每个 Head 改成自己的头部骨名。每个姿态写相同的一组骨骼，三个数依次为静置局部 XYZ 旋转角度。先用小角度确定转头轴。例子从第 1 帧到第 61 帧，30 FPS 时共 2 秒。

~~~sh
blender -b --factory-startup --disable-autoexec "bird.blend" --python-exit-code 1 -P webmr-bird-character/scripts/pose_clip.py -- "look.json" "bird-look.blend"
~~~

- blink_bone 指向已有 Blink 属性及眼睑驱动的骨。没有控制器时可先删除 blink_bone 字段测试姿态，再按[眼睑制作说明](../webmr-bird-character/references/blink.md)建好控制器。属性本身不会生成眼睑网格。
- 工具按关键姿态逐帧插值，保留场景帧率。它在新副本中重置骨骼变换、关闭该骨架的 NLA 叠加并激活新动作。适合直控骨，约束或 IK 骨架应映射到控制骨并检查实际姿态。
- 输出目录必须存在，输出文件和新动作不可重名。原工程保持原样。检查第 18 帧闭眼和第 61 帧复位。继续让 Agent 完成分区绑定和目标格式所需的动画烘焙。

## 5 · 验收与排错

先检查收翼正背、下拍极值、喙与胸、脚与地面或树枝。再实际加载 GLB，检查眨眼、循环边界、动作切换和根运动。遇到问题可按[返工表](../webmr-bird-character/references/fixes.md)提供镜头、片段和帧号。

- **网页没有眨眼**　检查眼睑节点的 weights 轨，Blender 驱动需要烘焙。
- **动作位移翻倍**　只让根骨或网页其中一方承担对应方向的移动。
- **压缩版无法加载**　先回到兼容 GLB，再核对目标加载器的 Meshopt 支持。
- **命令找不到 Blender**　改用可执行文件完整路径。PowerShell 调用带引号的路径时前置调用运算符 &。

运行 `python tests/check.py` 检查模板与工具。运行 `python tests/check.py --blender blender` 还会在临时目录创建测试骨架，写入小样、重新打开并验证控制值。这项测试不验证具体鸟种的造型或真实眼睑遮挡。

## 英文版与模板对照

项目初始化和 GLB 清点工具默认使用中文，命令末尾添加 `--lang en` 可使用英文。英文界面可将安装副本里的 [openai.en.yaml](../webmr-bird-character/agents/openai.en.yaml) 复制为 agents/openai.yaml。技能调用名保持不变。

| 中文 | English |
|---|---|
| [角色卡.md](../webmr-bird-character/assets/templates/角色卡.md) | [character.md](../webmr-bird-character/assets/templates/en/character.md) |
| [部件清单.csv](../webmr-bird-character/assets/templates/部件清单.csv) | [parts.csv](../webmr-bird-character/assets/templates/en/parts.csv) |
| [动作表.csv](../webmr-bird-character/assets/templates/动作表.csv) | [clips.csv](../webmr-bird-character/assets/templates/en/clips.csv) |
| [阶段验收.csv](../webmr-bird-character/assets/templates/阶段验收.csv) | [review.csv](../webmr-bird-character/assets/templates/en/review.csv) |
| [交接记录.md](../webmr-bird-character/assets/templates/交接记录.md) | [handoff.md](../webmr-bird-character/assets/templates/en/handoff.md) |
| [启动说明.md](../webmr-bird-character/assets/templates/启动说明.md) | [resume.md](../webmr-bird-character/assets/templates/en/resume.md) |
| [观察样例](../webmr-bird-character/assets/look.json) | [Look around](../webmr-bird-character/assets/look.en.json) |
