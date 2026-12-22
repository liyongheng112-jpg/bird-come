# Which files should I provide?

[简体中文](inputs.md)

Use the row closest to your starting point. You can begin planning before every asset is available.

| Starting point | Bring first | Helpful extras | First useful result |
|---|---|---|---|
| Character idea | Species or appearance, age and intended use | Style, movement footage, scale | Proposed clips, reference shot list and modeling plan |
| 2D artwork | Front or side PNG / JPG | Matching back view, upper and lower wing surfaces, eye and foot close-ups | Parts plan, landmarks and proxy shapes |
| Static mesh | A .blend, FBX, OBJ with MTL, or GLB plus required textures | Units, forward axis, rest pose, moving parts | Topology check, assembly, rig and skinning test |
| Rigged project | Latest edited project or rigged FBX or glTF with dependencies | Bone names, constraints, drivers and approved clips | Targeted fixes or new clips using the existing rig |
| Web asset | GLB or glTF with its .bin and textures | Loader, decoders, problem frame, browser and device | Inventory, reproduction and regression tests |
| Shot brief | Description or footage you have permission to use | Perch or nest position, dimensions and contact times | Contact constraints, timing and transitions |

## Decide what must survive export

Specify the source format, receiving application and version, and desired outputs. List any editable rig, independent clips, root motion, eyelid deformation or separate textures you need. Check the [format guide](../webmr-bird-character/references/formats.en.md). A static mesh needs rigging before it can perform skeletal animation.

## Before you hand over files

- Match scale and pose across views. Label left and right from the bird’s perspective. Distinguish folded and spread wings. Identify the preferred view when references disagree.
- Bring a compatible importer and material files for FBX or OBJ. Fused bills, holes around the eyes or wings welded to the back may need mesh repairs first.
- Mark editable files and reference-only files. Keep private work in your own workspace. Exclude credentials and assets you lack permission to share.
- Relative paths work well. Pack or supply external resources. For a bug, include the clip name, frame and viewing angle.

## Copy this brief

~~~text
Character and age = Adult penguin
Use and style = Educational website, stylized, close side view
Inputs = refs/side.png, source/penguin.blend, textures/
Preserve = Proportions and colors
Required = Shore idle, water entry, underwater swim loop, blinking
Skip = Aerial takeoff and branch gripping
Constraints = Water at height zero, horizontal movement handled by the website
Deliver = Editable copy, one multi-clip GLB and a web preview
Review = Slow down water entry and check the flippers, eyes and waterline
~~~
