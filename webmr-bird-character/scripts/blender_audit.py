"""Inspect the active Blender scene without editing or saving the project."""
import json
import bpy


def inspect_scene(scene):
    report = dict(blender=bpy.app.version_string, fps=scene.render.fps / scene.render.fps_base,
                  rigs=[], meshes=[], actions=[], missing_images=[])
    for obj in scene.objects:
        if obj.type == 'ARMATURE':
            bones = obj.data.bones
            report['rigs'].append(dict(name=obj.name, bones=len(bones),
                                       deform=sum(b.use_deform for b in bones),
                                       roots=[b.name for b in bones if not b.parent]))
        if obj.type != 'MESH':
            continue
        rig = obj.find_armature()
        keys = obj.data.shape_keys
        entry = dict(name=obj.name, vertices=len(obj.data.vertices),
                     rig=rig.name if rig else None, mirrored=obj.matrix_world.determinant() < 0,
                     shape_keys=[k.name for k in keys.key_blocks] if keys else [])
        if rig and any(m.type == 'ARMATURE' and m.use_vertex_groups for m in obj.modifiers):
            groups = {g.index for g in obj.vertex_groups
                      if g.name in rig.data.bones and rig.data.bones[g.name].use_deform}
            empty = excess = unnormalized = 0
            for vert in obj.data.vertices:
                weights = [w.weight for w in vert.groups if w.group in groups and w.weight > 1e-6]
                empty += not weights
                excess += len(weights) > 4
                unnormalized += bool(weights) and abs(sum(weights) - 1) > .001
            entry.update(no_deform_weight=empty, over_four=excess, sum_outside_tolerance=unnormalized)
        report['meshes'].append(entry)
    for action in bpy.data.actions:
        report['actions'].append(dict(name=action.name, frames=list(action.frame_range)))
    for image in bpy.data.images:
        if image.source == 'FILE' and image.filepath and not image.packed_file:
            from pathlib import Path
            if not Path(bpy.path.abspath(image.filepath, library=image.library)).is_file():
                report['missing_images'].append(image.name)
    return report


if __name__ == '__main__':
    print('BIRD_COME_AUDIT ' + json.dumps(inspect_scene(bpy.context.scene), ensure_ascii=False))
