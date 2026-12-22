# Choose a delivery format

[简体中文](formats.md)

Confirm destination application and version, units, axes and required data. Actual support depends on the installed exporter, plugins and receiving application. Evaluate other formats using the same process.

| Goal | Options | Verify |
|---|---|---|
| Continue editing in Blender | .blend | Controls, constraints, scripted drivers, shape keys, Actions and linked textures |
| Game skeletal animation | FBX, glTF, GLB | Deform bones, bind pose, units, forward axis, clip boundaries, root motion and expression tracks |
| Web, Three.js, WebXR | glTF, GLB | Clip names, lid weights, materials, external assets and decoders |
| Scene exchange | USD, USDA, USDC, USDZ | Support at both ends for skeletons, animation, morphs, materials and references |
| Baked surface motion | Alembic (.abc) | Frame range, time sampling, topology, UVs and normals. Keep the editable rig separately |
| Static models or printing | OBJ with MTL and textures, STL, PLY | Scale, orientation, normals and required colors. Static meshes cannot carry reusable skeletal clips |

## Minimal round trip

1. On a copy, pick a short clip with torso travel, joint rotation and a blink. Record FPS, endpoints, support contacts and rest dimensions.
2. Preserve the master. Bake unsupported controls, constraints and drivers to deform bones and supported morph channels as needed.
3. Reopen in an empty scene or target engine. Check height, forward direction, skeleton, textures, clip count, durations, closure and reset. Report any losses and propose alternative deliverables.
4. Export the full library after approval. Record files, dependencies, units, clip mappings and untested items. Produce game and web versions separately from the same master.

Use glb_inventory.py only for GLB. Inspect other assets with their corresponding application or importer. Renaming an extension cannot convert a file.
