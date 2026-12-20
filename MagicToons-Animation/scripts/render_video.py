"""Render the animation to an MP4 in the output folder."""
import os
import bpy

OUTPUT = os.path.join(os.path.dirname(bpy.data.filepath), "..", "output", "magictoons.mp4")


def render():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.image_settings.file_format = "FFMPEG"
    scene.render.ffmpeg.format = "MPEG4"
    scene.render.ffmpeg.codec = "H264"
    scene.render.filepath = os.path.abspath(OUTPUT)
    bpy.ops.render.render(animation=True)


if __name__ == "__main__":
    render()
