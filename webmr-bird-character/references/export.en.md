# Export and verification

[简体中文](export.md)

Choose a [format](formats.en.md) and reimport in the target application to confirm the required data survives. Apply the relevant checks from this web GLB example to other pipelines.

1. Select only character meshes and rig. Exclude studio lights, cameras, props and preview floor. Keep a separate export copy and editable master. Standardize names, root pose and FPS. Clear residual poses and initialize required tracks so a bill or foot cannot stay open or raised after switching.
2. Sample each Action independently and combine into one GLB. Use standard skeletal and morph channels for web playback. Bake driven values into glTF weights tracks. If automatic morph animation export is disabled, retain the subsequent track-writing step. Match shape count, names and order per node.
3. Check structure with the [inventory](../scripts/glb_inventory.py), then reopen in an empty scene and Three.js. Check each name, duration, loop, [lid closure and reset](blink.en.md), bill, wing orientation, foot support and texture alpha. Compare edits at identical times and camera angles. Align axes and first frames on reimport. Matching bounds can hide flipped surfaces.
4. Record contact pairs, frame ranges, visibility and approval. Review critical sequences every frame and add subframes near contact, reversals and cuts. Hidden shoulder overlap and layered feathers may be intentional. Investigate inversion, protrusion, detachment, holes and persistent sliding. Findings apply only to sampled poses and blends.
5. Judge round-trip errors against character scale. Separate preexisting contacts from new errors. Record static inspection, per-frame data, web observation and artist approval independently.

## Minimum regression coverage

| Change | Retest |
|---|---|
| Proportions, axes, origins, topology or vertex order | Joints, inverse binds, seam weights, all shapes, clips and export |
| Shoulder, fold, thickness or feather roots | Idle from four angles, mid-fold and spread, preen, takeoff, landing, leg and tail contact, flap and glide |
| Neck, bill length or Jaw | Closure, turns, foraging, pecking, preening and sudden dips |
| Sole, leg length, scale or speed | Standing, both walking speeds, jump and landing with and without external web travel |
| Clip names, removal or order | Mapping, defaults, loop list, sequences, web buttons and automated tests |
| Mesh merges, textures, compression or decoder | Decode all clips, check vertices, weights, matched pixels, alpha edges, draw calls and actual app loading |

## Optimization order

1. Record baseline bytes, meshes, geometric triangles, measured draw calls, bones and textures. Merge feathers only within the same side, material, skin and compatible morph semantics. Save names and vertex maps. Handle transparent layers, independent deformation and multi-material lids separately.
2. For lossless re-encoding compare resolution, color space, alpha and decoded pixels. Keep only smaller equivalent results.
3. Optionally use Meshopt without quantization. Keep a compatibility version. Configure the target decoder before loading GLB and compare decoded arrays and indices individually. Distinguish offline preview from application integration.
4. Sample all clips at matching times before and after optimization, including endpoints, contacts and loop boundaries. Match lights, view, device and resolution. Record differing pixel count and maximum error. Repeat the baseline render if needed.
5. Where requested, test actual devices with fixed resolution and camera. Separate loading, first frame and sustained playback. Log character count, duration, P95 frame time and scene load. File size alone cannot establish frame rate.
