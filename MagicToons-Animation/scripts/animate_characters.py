"""Add simple keyframe animation to the Fox and Rabbit objects."""
import bpy


def animate(name, start_x, end_x, frames=120):
    obj = bpy.data.objects.get(name)
    if obj is None:
        print(f"Object '{name}' not found, skipping")
        return
    obj.location.x = start_x
    obj.keyframe_insert(data_path="location", frame=1)
    obj.location.x = end_x
    obj.keyframe_insert(data_path="location", frame=frames)


if __name__ == "__main__":
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = 120
    animate("Fox", -5, 5)
    animate("Rabbit", 5, -5)
