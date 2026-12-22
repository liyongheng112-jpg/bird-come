# Bird Come · 鸟来

[简体中文](README.md)

**Can your bird fold its wings without turning them inside out? Can it land without sliding? Build a bird that holds up in slow motion, right down to the blink.**

Bird Come is a bird modeling, rigging and animation workflow for AI assistants and human artists. Install the skill in a compatible agent, share individual guides with a chat assistant, or follow them yourself in Blender.

![An adult crested ibis folds both wings against its sides and spreads them again](docs/media/ibis-wings.gif)

**Wing spread and fold** · Watch the wrists guide the flight feathers back along the body.

| Wingbeat · The shoulder leads and the tip follows | Looking around · Watch for two blinks |
|:---:|:---:|
| ![A continuous wingbeat seen from a three-quarter angle](docs/media/ibis-flight.gif) | ![The ibis turns its head both ways and blinks twice](docs/media/ibis-look.gif) |

All three loops show the same adult crested ibis at the original playback speed in our WebMR player.

Start with a sketch, a static mesh or a rig that needs fixing. Keep an editable **.blend**, deliver **FBX** to a game engine or **glTF / GLB** to the web, or choose **USD, Alembic or OBJ** for other pipelines. [Choose a format](webmr-bird-character/references/formats.en.md)

[Quick start](docs/guide.en.md) · [Input checklist](docs/inputs.en.md) · [All English resources](docs/english.md) · [Troubleshooting](webmr-bird-character/references/fixes.en.md)

## Three shots, three different rigs

| Shot | Controls to plan | What to watch |
|---|---|---|
| A songbird hops onto a branch, looks back and blinks | Toe targets, a segmented neck and six eyelid shapes per lid | Do the toes wrap around the branch? Does the eye close fully? |
| A penguin slips into the water | Belly support, waterline and flipper strokes | Does the center of mass move smoothly through entry? |
| A long-necked bird rises from its nest and flies off | Leg flexion, shoulder attachment, neck posture and root motion | Do the feet stay planted until liftoff? Does the next shot reset correctly? |

**One production example** · An adult crested ibis carried 16 clips in one GLB, including foraging, preening, settling into a nest and flying off. Combining compatible wing meshes took the bird from **91 to 17 draw calls** in its standalone viewer. We compared **3,226 poses** across the compressed and compatibility builds. Results depend on the model, renderer and device.

## Try this prompt

Give your assistant the [English skill instructions](webmr-bird-character/SKILL.en.md) and the relevant references, or [install the complete skill](docs/guide.en.md).

~~~text
Follow the Bird Come workflow. My chick cannot fly yet. The source files are in chick/.
Inspect the mesh and textures, then propose a clip list. Include blinks and begging.
Skip adult takeoff. After approval, make the clips together, preserve the Blender
master and deliver an animated FBX.
~~~

## What you can do

- **With images** · Plan separate parts, missing views, joint landmarks and actions.
- **With a mesh and Blender** · Have an agent adapt scripts for your character, rig and skin it, build wings and lids, and produce editable actions.
- **With an animated asset** · Plan conversion, split or combine clips, and verify axes, motion, materials and playback.

Four tools cover project setup, Blender scene inspection, [pose animation](webmr-bird-character/assets/look.en.json) and GLB inventory. File support depends on your local software, plugins and importer. The package includes no character models, universal auto-skinning tool or third-party generation credits. Approve the clip list once for batch production, or request a step-by-step review.

[Installation and first run](docs/guide.en.md) · [Copy a project brief](docs/inputs.en.md) · [Example clip timings](webmr-bird-character/references/ibis.en.md)
