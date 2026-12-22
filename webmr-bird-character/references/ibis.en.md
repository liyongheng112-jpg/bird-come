# Crested ibis animation example

[简体中文](ibis.md)

These values come from an early adult rig. Later birds added default blinking, separate nest and rise clips and a departure sequence with root travel. Remeasure for each character. The original runtime identifiers are included in file order.

| Clip | Identifier | Seconds | Playback and review |
|---|---|---:|---|
| Idle | 自然待机 | 5 | Loop with quiet breathing and stable feet. Shared transition pose |
| Look around | 左右观察 | 4 | Once. Distribute turns along the neck, pause each way and return |
| Walk | 普通行走 | 2 | Loop with two steps over 0.38 m at external speed 0.19 m/s |
| Brisk walk | 快速行走 | 1.5 | Loop with two steps over 0.45 m at 0.30 m/s. Match gait phase |
| Forage | 低头觅食 | 5 | Loop with occasional slight gape and coordinated head, neck and torso balance |
| Peck and swallow | 啄食吞咽 | 2 | Once. Dip, touch, lift and swallow in order |
| Preen | 整理羽毛 | 5 | Once. Turn to the left wing three times and check beak clearance |
| Spread wings | 展翅 | 2 | Once from standing. Hold or transition |
| Fold wings | 收翅 | 2 | Once to standing. Inspect both surfaces, tips and tail fan |
| Take off | 起飞 | 3 | Once. Grounded at frame 32, airborne at 33, join flapping at 91 |
| Flap | 循环扑翼 | 1 | Loop with matching endpoints and delayed tips |
| Glide | 滑翔 | 4 | Loop from flap frame 24. Check continuous velocity |
| Land | 降落 | 3 | Once from glide. Touch at 1.5 s, cushion impact and fold into idle |

**Timing** — At 30 FPS frame 1 is time zero and frame 24 is 23/30 s. Keep frame 31 as the closing sample of a one-second loop and preview frames 1–30. Check boundary positions and velocities. Look up clips using their original names instead of indices and maintain a mapping in the clip sheet.

**Travel** — For in-place walking use distance per cycle ÷ period × uniform model scale × playback rate. Measure stride from the supporting foot in world space. Takeoff and landing bake vertical travel, leaving horizontal travel to the player. During the first 1.5 s of landing, advance 0.75 m. With u = clamp(time / 1.5, 0, 1), displacement in meters is 0.75 × (1 − (1 − u)²). Stop at touchdown. Recalibrate chicks for leg length, motion range, bill reach and contacts.

**Sequence checks** — Idle → look → idle, walk ↔ brisk walk, forage → peck → idle, spread → fold, idle → takeoff → flap → glide → land → idle. Slow flapping near the matching glide pose. Check transition timing before blaming a clip for a hard cut.
