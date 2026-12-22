# Bird Come · Bird rigging and animation across AI assistants

A perching bird needs toe contact. A swimming penguin needs a waterline. Start with the movement your shot needs, then choose controls, contact tests and export settings.

Use the skill folder with an agent that reads SKILL.md, share relevant guides with a chat assistant, or follow the workflow manually. The Blender scripts run locally. A text-only assistant can help plan and write code without accessing your project.

Choose delivery by destination. Keep a .blend master for editing, consider FBX for game engines, glTF or GLB for the web, USD for scene exchange, Alembic for baked geometry, and OBJ for static meshes. Check the actual exporter and importer for support. The bundled asset inventory reads GLB only.

### Codex setup example

Copy the entire [webmr-bird-character](../webmr-bird-character/SKILL.md) folder into your Codex skills directory, usually `~/.codex/skills/`. Back up an existing installation first. Start a new session and try this prompt.

~~~text
Use $webmr-bird-character. My source is bird.blend. This juvenile cannot fly yet.
Inspect the existing rig, plan a feeding and resting sequence with blinks,
then wait for my clip list approval. Keep the source intact. Reply in English.
~~~

Reference images are enough for planning. For rigging, bring a mesh with its textures. For animation edits, include the latest editable project and existing controls. For web debugging, share the GLB, clip name, time and target loader. No bird models or commercial generation services are bundled.

The skill includes Python utilities for project setup and GLB inspection, a Blender scene audit, and a JSON-driven pose baker for an existing rig. The agent adapts the remaining modeling and animation work to each project. See the [Chinese manual](guide.md) for commands and [input checklist](inputs.md) for examples.

Run `python tests/check.py --blender blender` from the repository root to test the tools using a temporary armature.
