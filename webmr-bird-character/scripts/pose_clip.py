"""Bake a mapped pose list into a fresh Blender Action on a project copy."""
import bpy
import json
import math
import sys
from pathlib import Path
from mathutils import Euler, Matrix

if not bpy.app.background or not bpy.data.filepath:
    raise SystemExit("Open an existing .blend in background mode.")
config, output = sys.argv[sys.argv.index("--") + 1:]
dst = Path(output).resolve()
if dst.exists() or dst.suffix.lower() != ".blend" or not dst.parent.is_dir():
    raise SystemExit("Choose an unused .blend filename under an existing folder.")
spec = json.loads(Path(config).read_text(encoding="utf-8-sig"))
scene = bpy.context.scene
rig = scene.objects[spec["rig"]]
name = spec["action"].strip()
if rig.type != "ARMATURE" or not name or bpy.data.actions.get(name):
    raise ValueError("Check rig and choose a new action name.")
poses = spec["poses"]
frames = [p["frame"] for p in poses]
if len(frames) < 2 or frames != sorted(set(frames)) or frames[0] != 1 or any(type(f) is not int for f in frames):
    raise ValueError("Frames must start at 1 and strictly increase.")
names = set(poses[0]["bones"])
if not names or any(set(p["bones"]) != names for p in poses):
    raise ValueError("Use the same nonempty bone list at every pose.")
bones = {n: rig.pose.bones[n] for n in names}
blink = spec.get("blink_bone")
if blink and "Blink" not in rig.pose.bones[blink]:
    raise ValueError("Blink requires an existing custom property and eyelid drivers.")
for p in poses:
    for angles in p["bones"].values():
        if len(angles) != 3 or not all(math.isfinite(v) for v in angles):
            raise ValueError("Expected three finite local angles per bone.")
    if blink and not 0 <= p["blink"] <= 1:
        raise ValueError("Blink must be between 0 and 1.")
ad = rig.animation_data_create()
if ad.use_tweak_mode:
    raise ValueError("Exit NLA tweak mode first.")
if ad.action:
    ad.action.use_fake_user = True
ad.action = None
ad.use_nla = False
# Reset unkeyed pose transforms on the working copy. Preserve existing rotation modes.
for b in rig.pose.bones:
    b.matrix_basis = Matrix.Identity(4)
act = bpy.data.actions.new(name)
act.use_fake_user = True
ad.action = act
rotations = {n: [Euler(tuple(map(math.radians, p["bones"][n])), "XYZ").to_quaternion()
                 for p in poses] for n in names}
previous = {}
for i, (start, end) in enumerate(zip(frames, frames[1:])):
    for f in range(start if i == 0 else start + 1, end + 1):
        t = (f - start) / (end - start)
        t = t * t * (3 - 2 * t)
        for n, b in bones.items():
            q = rotations[n][i].slerp(rotations[n][i + 1], t)
            if n in previous and q.dot(previous[n]) < 0:
                q.negate()
            previous[n] = q.copy()
            if b.rotation_mode == "QUATERNION":
                key = "rotation_quaternion"
                b.rotation_quaternion = q
            elif b.rotation_mode == "AXIS_ANGLE":
                key = "rotation_axis_angle"
                axis, angle = q.to_axis_angle()
                b.rotation_axis_angle = (angle, *axis)
            else:
                key = "rotation_euler"
                b.rotation_euler = q.to_euler(b.rotation_mode, b.rotation_euler)
            b.keyframe_insert(data_path=key, frame=f, group=n)
        if blink:
            head = rig.pose.bones[blink]
            head["Blink"] = float((1-t)*poses[i]["blink"] + t*poses[i+1]["blink"])
            head.keyframe_insert(data_path='["Blink"]', frame=f, group=blink)
scene.frame_start, scene.frame_end = 1, frames[-1]
scene.frame_set(1)
if act.frame_range[1] != frames[-1]:
    raise RuntimeError("No channels created")
if "FINISHED" not in bpy.ops.wm.save_as_mainfile(filepath=str(dst), check_existing=True):
    raise RuntimeError("Could not save the project copy")
print("BIRD_COME_CLIP", act.name, frames[-1], dst)
