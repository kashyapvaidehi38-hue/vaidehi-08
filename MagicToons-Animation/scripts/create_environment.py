"""Build a simple environment: ground plane, sun light and camera."""
import bpy


def create_environment():
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
    bpy.context.object.name = "Ground"

    bpy.ops.object.light_add(type="SUN", location=(5, -5, 10))
    bpy.context.object.name = "Sun"

    bpy.ops.object.camera_add(location=(0, -12, 4), rotation=(1.3, 0, 0))
    bpy.context.object.name = "MainCamera"
    bpy.context.scene.camera = bpy.context.object


if __name__ == "__main__":
    create_environment()
