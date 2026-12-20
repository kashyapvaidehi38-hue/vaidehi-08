# MagicToons Animation

A Blender-based 3D animation project featuring a fox and a rabbit.

## Structure

| Folder | Purpose |
|---|---|
| `assets/` | Characters, environments, textures, sounds, music |
| `blender/` | `.blend` files (fox, rabbit, final animation) |
| `scripts/` | Python scripts run with Blender |
| `previews/` | Quick preview renders |
| `output/` | Final rendered video |

## Usage

Run from the project root (requires Blender on your PATH):

```
blender -b blender/animation.blend -P scripts/create_environment.py
blender -b blender/animation.blend -P scripts/animate_characters.py
blender -b blender/animation.blend -P scripts/render_video.py
```

> Note: the `.blend` files are empty placeholders. Create and save your models from Blender before running the scripts.
