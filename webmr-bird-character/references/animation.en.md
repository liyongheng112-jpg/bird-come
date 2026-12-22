# Clip planning and motion

[简体中文](animation.md)

Define name, seconds, sample rate, start and end poses, contacts, loop mode, displacement owner and review camera per clip. Recommend a selection and confirm once before batch work. Follow individual reviews when requested.

- Start loops at frame 1 and close at 1 + duration × FPS. Keep the closing sample and skip that duplicate during playback. Check position and velocity across the boundary at full speed and in slow motion. Extend short cycles before adding [blinks](blink.en.md).
- Give each transition clear endpoints. Lowering into a nest ends with belly support. Rising begins there and ends standing. Distinguish lowering from a settled hold. Reuse approved clips, remove duplicate join frames and align quaternion signs before interpolation.
- Measure support drift using world-space soles or toes. For in-place walking covering d meters per T seconds, use external speed d/T × model scale × playback rate. Check webbed feet against stroke and recovery paths. Avoid adding external travel already in the root.
- Track dorsal surfaces and leading edges on both sides through shoulder, elbow and wrist folding. Lead flaps from the shoulder and match wing angle and velocity entering a glide. Include braking, impact absorption and folding on landing where supported by reference. Substitute relevant motion for flightless birds.
- Initialize root, bill, lids, tail and wing controls in each Action. Test fly-away to idle, closed to open eyes and repeated playback. Map source and runtime names when they differ.
- Use speed multipliers for the same gait. Author separate clips for changes in contact such as running, jumping, gripping and swimming. Check fast flapping for apparent reversal in the target player and adjust sampling or stylized timing.

See the [ibis sequence](ibis.en.md) for timing details.
