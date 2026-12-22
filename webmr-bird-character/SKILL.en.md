# Bird Come · Bird rigging and animation

[简体中文](SKILL.md)

Use this guide in a skill-aware agent, a conversational assistant or a manual workflow. Execute within the available permissions or provide locally runnable steps. Label anything unexecuted. The Blender scripts need bpy. The inventory reads GLB only.

## Choose the starting point

- For a planning question, provide a plan. For ongoing work read the character brief, latest artist-edited master and pending reviews. Preserve approved proportions, clip choices and timing. Keep each new character in one workspace directory with versions inside.
- Check Blender, Python, exporters and target player. With images alone, propose parts, missing views and clips. When production is authorized, build Blender proxies or accept external geometry. Rigging requires a mesh.
- Inspect a model copy for units, orientation, materials, topology and skeleton. Inventory existing bone names, constraints, Action slots, drivers and shape keys. Preserve controls and keep fixes local. Disable embedded automatic scripts in unfamiliar files.
- Use the [movement guide](references/species.en.md) to identify body type, age, environments, contacts and special features. Combine categories where useful. Group only questions that affect production decisions.

## Production and approval

1. Record scale, axes, source permissions and target platform in the brief. Choose parts with [assembly and rigging](references/model.en.md). Prefer reusable Blender Python scripts with object names, directions, seeds, joints and output directories in character configuration. Keep editable masters and protect manual edits at each stage.
2. Try the hardest pose first, such as a fold, branch grip, swim stroke, long-neck dip or sprint. See [troubleshooting](references/fixes.en.md). Include [six-stage blinks](references/blink.en.md) in every clip by default and honor explicit exceptions.
3. Before final animation, recommend required, optional and omitted clips with purpose, endpoints, loop mode, contacts and displacement ownership. Confirm once or follow an existing approved list. Produce and review in batches unless the user requests individual steps. Record list approval separately from playback approval.
4. Name each Action using the [animation guide](references/animation.en.md). Combine or separate files per [target format](references/formats.en.md) and user preference. One GLB is a web default. Preview individual clips and sequences, checking resets. Reuse the existing viewer when available and report actual coverage.
5. Follow [export and regression checks](references/export.en.md). Keep a compatibility copy. Obtain permission before decimation, resolution reduction or downsampling. Check affected clips and joins after local edits. Recheck the entire library after shared rig, skin, export or compression changes. Test performance on request.
6. Update the brief, file locations, clip sheet and review log. Report results, risks and untested areas. For a specified runtime directory, keep originals, copy final assets and dependencies and compare SHA-256 hashes. Exclude personal projects and absolute paths from public skills. See the [ibis example](references/ibis.en.md).

## Tools

Replace SKILL_DIR with the installed directory. Use Python 3.9+ with the standard library for standalone tools. Keep outputs in the project.

~~~sh
python "SKILL_DIR/scripts/init_project.py" "Songbird" --parent "workspace" --lang en
python "SKILL_DIR/scripts/glb_inventory.py" "bird.glb" --lang en
blender --background --factory-startup --disable-autoexec "bird.blend" --python-exit-code 1 --python "SKILL_DIR/scripts/blender_audit.py"
~~~

For a directly controllable rig, copy the [look example](assets/look.en.json), adapt rig and bone names and run [pose_clip.py](scripts/pose_clip.py) in place of the audit script with `-- "config.json" "new-copy.blend"` appended. Use the same bone set in each pose with local XYZ angles in degrees. Supply an existing Blink driver or omit blink_bone for rotation only. The tool resets the copy's pose and disables armature NLA layering. Initialization refuses overwrites. Inventory and audit are read-only. Review playback and appearance separately.
