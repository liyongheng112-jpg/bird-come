# Parts, assembly and rigging

[简体中文](model.md)

## 01 · Plan from the motion

Mark the head and neck, eye sockets, beak hinge, shoulders, elbows, wrists, hips, ankles, soles and tail base in matching front, side and rear views at the same scale. Use proxies and label assumptions where views are missing. Choose rigid attachments, flexible skinning or shape keys for independently moving parts.

- A fused head and body can use separate head, neck, chest and tail weight regions. If the bill must open, inspect for fused halves. Separate them on a copy and build interior surfaces as needed. See [eyelids](blink.en.md).
- Leave hidden overlap at joints between separate parts. Tell the artist or generator which parts to omit to avoid duplicate wings, legs or tails. Keep original images and reproducible attachment dimensions.
- The following feather layout applies to independent flight feathers. Adapt it for short wings, flippers or simplified designs using the [movement guide](species.en.md). Counts below describe one adult ibis.

## 02 · Prototype one wing in motion

1. Define local axes, feather root origins, length direction and surface orientation. Store placement along a curve, length, width, thickness, bend, twist, spread, layer spacing, gradient and random seed. Place flight feathers first, then coverts and shoulder down.
2. The adult used 40 meshes per side with one core, one shoulder down group, 10 primaries, 12 secondaries, 4 tertials and 12 greater coverts. Taper the continuous flexible core from shoulder to tip. Primaries follow wrist and tip, secondaries follow the forearm. Cover the roots with the layer above and blend the outer edge into the longest feathers.
3. Inspect layers from front and back, thickness along the span and wrist crossings from above at an angle. Use a few fine shoulder layers with soft alpha edges. Check backlighting and oblique views. Freeze vertex count and order before approving shape keys. Remap keys after topology edits.
4. Test spread, fold and flap against a proxy torso for shoulder contact and wrap direction. Save an adjustable rig, baked copy, short target-format sample and multiple views. After mirroring, recheck normals, bone axes, names and overlap direction on each side.
5. Test early in the destination application. Temporarily color the dorsal surface, underside and leading edge differently. Inspect each wing at 0%, 25%, 50%, 75% and 100% fold from front, side, rear and above at an angle. A side silhouette alone cannot confirm orientation.

## 03 · Assemble and freeze

| Stage | Procedure | Acceptance |
|---|---|---|
| Assembly | Blender meters, Z up, facing −Y, bird's left +X, .L and .R. Scale to torso, align bill and legs, mirror wing | Symmetric spread, closed bill, soles on floor and correct sides |
| Manual fit | Let the artist adjust proportions, shoulders, jaw pivot and stance. Save separately and record a checksum | Reopen to confirm. Use this approved file downstream and protect it from regeneration |
| Transforms | Apply rotation and nonuniform scale on a copy. Preserve required origins and custom normals, check negative scale | Compare world vertices, normals and matching renders for dark edges |
| Topology | Flag loose vertices, zero-area faces, open or nonmanifold edges, overlaps and UV duplicates. Test welding in memory | Locate each issue. Seam partners move together and textures remain intact |

The ibis head and body had 2,880 coincident vertex groups across UV seams. Welding by distance can alter normals and seams. Map paired vertices and synchronize weights first. Save screenshots distinguishing hidden overlap from visible clipping.

## 04 · Approve each rig region

- **Skeleton** — Use one armature with separate control, mechanism and deformation bones. Check root, pelvis, spine, chest, neck segments as needed, head, Jaw, tail, shoulders, elbows, wrists, legs, feet and toes. Reuse names where useful and recompute positions, axes, rest lengths and bind matrices.
- **Torso and bill** — Skin flexibly and distribute pitch and turns along the neck. Attach the upper bill rigidly to Head and rotate the lower around Jaw. Check closed contours, slight opening and maximum gape. Add an upper bone only for independent movement.
- **Legs** — Test flexion, support, lift, landing and toe base stability early. Adding Foot.L/R during walking brought the adult to 102 deform bones. For four-influence loaders, keep at most four active weights per vertex, normalize and check seams, unweighted vertices and wrong-side assignments.
- **Wings** — Skin the core and attach main flight feathers to designated bones. The adult used MCH_Pivot.L/R with Resting_Wing, Power, Lift, Recovery and Follow shapes. Anchor shoulders in torso space. Delay wrist and tip reversals slightly.
- **Combined stress test** — Combine head dip, open bill, bent legs, raised tail and folded wings at extremes. Inspect shoulder roots, bill against chest, legs against tail and flight feathers against tail fan. The adult narrowed its tail late in folding. Recalculate thresholds and amount for each tail width. Include idle, primary movement and a key contact cycle in the first playable sample.
