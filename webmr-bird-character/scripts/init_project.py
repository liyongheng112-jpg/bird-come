"""Create a bird project in the caller's workspace, never in the skill."""
import argparse
from pathlib import Path
import re
import shutil

def main():
    parser = argparse.ArgumentParser(description='新建独立的 WebMR 鸟类角色目录')
    parser.add_argument('name')
    parser.add_argument('--parent', type=Path, default=Path.cwd())
    args = parser.parse_args()
    if not re.fullmatch(r'[\w-]{1,60}', args.name) or re.fullmatch(
        r'CON|PRN|NUL|AUX|COM[1-9]|LPT[1-9]', args.name, re.I
    ):
        parser.error('角色名仅用文字、数字、下划线和短横线，避开系统保留名')
    skill = Path(__file__).resolve().parents[1]
    parent = args.parent.resolve()
    if not parent.is_dir() or parent == skill or skill in parent.parents:
        parser.error('请指定技能目录之外的已有工作区')
    root = parent / args.name
    templates = skill / 'assets' / 'templates'
    sources = [templates / n for n in ('角色卡.md', '部件清单.csv', '动作表.csv', '阶段验收.csv')]
    if not all(p.is_file() for p in sources):
        parser.error('模板缺失或数量异常，未创建项目')
    try:
        root.mkdir(exist_ok=False)
    except FileExistsError:
        parser.error('目标已存在，未写入')
    for src in sources:
        dest = root / src.name
        if src.suffix == '.csv':
            shutil.copyfile(src, dest)
        else:
            text = src.read_text(encoding='utf-8').replace('{{角色名}}', args.name)
            dest.write_text(text, encoding='utf-8')
    print(root)

if __name__ == '__main__':
    main()
