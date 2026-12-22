# Bird Come user manual

[简体中文](guide.md)

## 1 · Choose your setup

- **Agent with SKILL.md support** · Download and unzip the repository. Copy the entire webmr-bird-character directory into the location your agent expects. Preserve the relative paths of scripts, assets and references. Follow the host’s invocation syntax.
- **Chat assistant** · Share [SKILL.en.md](../webmr-bird-character/SKILL.en.md) and the relevant references. Ask it to inspect your inputs and list the steps and tools required. When the assistant cannot access your machine, review and run its scripts locally.
- **Manual workflow** · Start with the [movement guide](../webmr-bird-character/references/species.en.md) and [assembly guide](../webmr-bird-character/references/model.en.md). The tools below can run independently.

### Codex installation example

Run one of these examples from the extracted repository root. The default directory is ~/.codex/skills. Adjust it if you use a custom CODEX_HOME. Back up an existing installation before replacing it.

**Windows PowerShell**

~~~powershell
$dest = Join-Path $HOME ".codex/skills/webmr-bird-character"
if (Test-Path $dest) { throw "Back up the existing skill first" }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse ./webmr-bird-character $dest
~~~

**macOS / Linux**

~~~sh
mkdir -p "$HOME/.codex/skills"
test ! -e "$HOME/.codex/skills/webmr-bird-character" && cp -R webmr-bird-character "$HOME/.codex/skills/"
~~~

Keep SKILL.md at the top of the installed directory. Start a new session and type `$webmr-bird-character`. If discovery fails, check the directory depth and skill location. The default display name includes “Bird Come”. For an English interface, copy [openai.en.yaml](../webmr-bird-character/agents/openai.en.yaml) over agents/openai.yaml in your installed copy. The invocation ID stays the same.

## 2 · Your first conversation

Gather the [input files](inputs.en.md). You can discuss parts before you have a mesh. Tell the assistant which program and version will receive the files and [what must survive export](../webmr-bird-character/references/formats.en.md). Replace the Codex invocation below with “Follow Bird Come” in other tools.

~~~text
Use $webmr-bird-character and reply in English. My references are in refs/
and my source is bird.blend. This adult songbird lands on a branch.
Check the eyes, bill, shoulders and toes. Suggest clips and list missing files.
Keep the original intact.
~~~

Once you know the scope, approve all clips together.

~~~text
Keep idle, look back, grip branch, spread wings and fly away. Include blinks.
Skip walking. Make the full set. Connect perching to departure using root motion.
Deliver an editable .blend, one GLB and a viewer with individual clip controls.
~~~

For a game pipeline, try this alternative.

~~~text
Use parrot.fbx and textures/. Keep bone names and in-place movement.
Deliver an editable .blend and one FBX per action. Check grip and blinks
in the target engine. List any checks you could not perform.
~~~

An approved clip sheet can replace the planning round. Request a pause after each clip if preferred. When resuming, identify the latest manual edit and protected elements.

## 3 · Run the tools directly

Run from the repo root and replace example paths. The Python utilities need Python 3.9+ with the standard library. Run the Blender scripts inside Blender. The test environment used Blender 5.3.1. Use the full executable path if needed.

~~~sh
python webmr-bird-character/scripts/init_project.py "Songbird" --parent "." --lang en
python webmr-bird-character/scripts/glb_inventory.py "bird.glb" --lang en
blender -b --factory-startup --disable-autoexec "bird.blend" --python-exit-code 1 -P webmr-bird-character/scripts/blender_audit.py
~~~

The first command creates character.md, parts.csv, clips.csv and review.csv and refuses to overwrite a project. The second prints a fingerprint, clip durations, weight channel counts, geometry counts and required extensions without decoding the model. The third prints JSON starting with BIRD_COME_AUDIT, including armatures, shape keys, vertex weights and potentially missing images. Check specialized rigs manually. Only open trusted files.

## 4 · Create an editable look-around clip

Copy [look.en.json](../webmr-bird-character/assets/look.en.json) into your workspace as look.json. Replace rig with your armature object name, and each Head with your actual head bone name. Use the same bone set in every pose. The three numbers are local XYZ rotations in degrees relative to rest. Test the axis with a small rotation first. Frames 1–61 span two seconds at 30 FPS.

~~~sh
blender -b --factory-startup --disable-autoexec "bird.blend" --python-exit-code 1 -P webmr-bird-character/scripts/pose_clip.py -- "look.json" "bird-look.blend"
~~~

- blink_bone identifies a bone with an existing Blink property and eyelid drivers. Remove that field for a rotation-only test. Follow the [eyelid guide](../webmr-bird-character/references/blink.en.md) to build geometry and drivers.
- The script interpolates per frame at the scene frame rate. It resets pose transforms on the copy, disables NLA layering on the armature and activates the new action. For constrained rigs or IK, target the control bones and check the evaluated result.
- Use an existing output directory and unused file and action names. The source stays intact. Inspect the closed eyes at frame 18 and the reset at frame 61. Then finish skinning and bake for your delivery format.

## 5 · Review and troubleshoot

Check both wing surfaces, the lowest downstroke, bill clearance and foot contact. Open the export in the target application and inspect blinks, loops, transitions and root motion. Include camera angle, clip and frame in [bug reports](../webmr-bird-character/references/fixes.en.md).

- Missing web blinks? Check the eyelid weights tracks. Bake Blender drivers.
- Double travel? Assign each direction to either the root or the player.
- Compressed file fails to load? Test the compatibility GLB and verify Meshopt support.
- Blender command missing? Supply the full path. In PowerShell, use & before a quoted executable path.

Run `python tests/check.py` for template and inventory checks. Add `--blender blender` to create a temporary armature, bake and reopen a clip, and verify control values. This test does not assess species-specific appearance or eyelid coverage.
