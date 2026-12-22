# Build and verify blinks

[简体中文](blink.md)

This procedure draws on chick and adult rigs. Work from each bird's resting mesh and sockets. Reuse equivalent eyelids after checking them.

## Eyelids and control

1. Put the resting head in consistent units and coordinates. Preserve eye textures and face geometry. Measure each center, corners, width, height, socket tangent and outward normal. Build a BVH from head faces, excluding the beak and crest. Raycast inward from in front of each eye to fit each side separately.
2. Make UpperLid and LowerLid with .L and .R suffixes. Start with 36 segments across and 10 in depth. Retract open lids into the rim. Let the upper travel farther and the lower lift slightly. Overlap a little along a curve just below center. Reproject intermediate shapes with clearance along normals and bury roots and corners in the rim. Correct winding per side and lid, then shade smooth. Sample nearby skin, try roughness 0.72 and give the last upper row a thin dark edge. Check bulges and occlusion during turns.
3. Bind all four lids to the rig with full Head weight. Add a Blink property from 0 (open) to 1 (closed) to the Head pose bone. Keep an open Basis and six relative shapes Blink_01 through Blink_06 per lid, sampled at k/6. Drive shape k with `max(0,1-abs(6*t-k))` where t reads `pose.bones["Head"]["Blink"]`. Avoid duplicating existing controls.

## Animation and export

- Key Blink on Head in every Action. At 30 FPS use linear values **0, 0.32, 0.77, 1, 1, 0.78, 0.43, 0.14, 0** from three frames before closure to five after. Convert by time at other rates. Vary timing with breathing, turns, swallowing and settling. Extend short loops to space blinks naturally. Check edits for double blinks. Normally start and end at zero, or match the preceding shot.
- Sample six evaluated weights per lid per frame, excluding Basis. Write glTF weights channels per lid in target order. Share samplers only for identical samples. Check for automatic tracks before adding any. Preserve the dark upper edge as a separate material primitive and retain independent lid deformation through merges.
- Review open, half-closed, fully closed and reset in front, profile, oblique, turning and upward poses. Look for exposed whites, obstructed open eyes, protruding corners or pulled cheeks and bill. Reimport the GLB and check each clip, transition and loop in Three.js. All lid primitives should agree. The sum of each weight times k/6 should recover Blink. Compare optimized and master versions at matching times and log suspect frames and approved exceptions.
