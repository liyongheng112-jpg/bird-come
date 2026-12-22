"""Run with Python 3.9+. Optionally pass --blender PATH."""
import argparse
import csv
import json
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
skill = root / "webmr-bird-character"
scripts = skill / "scripts"
parser = argparse.ArgumentParser()
parser.add_argument("--blender")
args = parser.parse_args()


def run(*cmd, ok=True):
    proc = subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace")
    if (proc.returncode == 0) != ok:
        raise RuntimeError(proc.stdout[-1500:] + proc.stderr[-1000:])
    return proc.stdout


for path in [root / "README.md", root / "README.en.md", *skill.rglob("*.md"), *(root / "docs").glob("*.md")]:
    for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding="utf-8")):
        if "://" not in link:
            assert (path.parent / link.split("#")[0]).exists(), link
with tempfile.TemporaryDirectory() as td:
    folder = Path(td)
    init = [sys.executable, "-X", "utf8", scripts / "init_project.py", "小鸟", "--parent", folder]
    run(*init)
    run(*init, ok=False)
    for path in (folder / "小鸟").glob("*.csv"):
        rows = list(csv.reader(path.open(encoding="utf-8-sig")))
        assert all(len(row) == len(rows[0]) for row in rows)
    run(*init[:4], "Finch", "--parent", folder, "--lang", "en")
    en = folder / "Finch"
    assert "Finch" in (en / "character.md").read_text(encoding="utf-8")
    for zh_name, en_name in zip(["部件清单", "动作表", "阶段验收"], ["parts", "clips", "review"]):
        def shape(file):
            with file.open(encoding="utf-8-sig") as stream:
                return [len(row) for row in csv.reader(stream)]
        assert shape(en / (en_name + ".csv")) == shape(folder / "小鸟" / (zh_name + ".csv"))
    data = b'{"asset":{"version":"2.0"}} '
    path = folder / "empty.glb"
    path.write_bytes(struct.pack("<4sIII4s", b"glTF", 2, 20+len(data), len(data), b"JSON")+data)
    inv = [sys.executable, "-X", "utf8", scripts / "glb_inventory.py", path]
    assert json.loads(run(*inv))["clipCount"] == 0
    assert json.loads(run(*inv, "--lang", "en"))["clipCount"] == 0
    path.write_bytes(b"broken")
    err = subprocess.run([*inv, "--lang", "en"], capture_output=True)
    assert err.returncode and b"Invalid GLB" in err.stderr
    run(*inv, ok=False)
    if args.blender:
        src, dst = folder / "rig.blend", folder / "clip.blend"
        base = [args.blender, "-b", "--factory-startup", "--disable-autoexec", "--python-exit-code", "1"]
        code = f"""import bpy
bpy.ops.object.armature_add()
o=bpy.context.object
o.name='BirdRig'
b=o.pose.bones[0]
b.name='Head'
b['Blink']=0.0
bpy.ops.wm.save_as_mainfile(filepath={str(src)!r})
"""
        run(*base, "--python-expr", code)
        bake = [*base, src, "-P", scripts / "pose_clip.py", "--", skill / "assets/look.json", dst]
        bake[-2] = skill / "assets/look.en.json"
        run(*bake)
        run(*bake, ok=False)
        probe = """import bpy
s=bpy.context.scene
b=s.objects['BirdRig'].pose.bones['Head']
s.frame_set(18)
assert b['Blink']>.99 and b.rotation_quaternion.angle>.2
s.frame_set(61)
assert b['Blink']==0 and b.rotation_quaternion.angle<.001
"""
        result = run(*base, dst, "-P", scripts / "blender_audit.py", "--python-expr", probe)
        report = json.loads(result.split("BIRD_COME_AUDIT ")[1].splitlines()[0])
        assert report['actions'][0]['frames'] == [1, 61]
        print("Blender", report["blender"], "clip, blink control and reset OK")
print("Documentation, project templates and GLB inventory OK")
