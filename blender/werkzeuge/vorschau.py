"""Rendert eine Kontrollansicht einer FBX-Landmarke (Workbench, ohne Oberfläche).

blender -b --factory-startup -P blender/werkzeuge/vorschau.py -- <eingabe.fbx> <ausgabe.png> [azimut_grad] [hoehe_grad]
"""
import math
import sys

import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
fbx, png = argv[0], argv[1]
az = math.radians(float(argv[2]) if len(argv) > 2 else 210)
el = math.radians(float(argv[3]) if len(argv) > 3 else 18)

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
bpy.ops.import_scene.fbx(filepath=fbx)
obs = [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("Kalibrierung")]
for o in [o for o in bpy.data.objects if o.name.startswith("Kalibrierung")]:
    bpy.data.objects.remove(o, do_unlink=True)
farben = {"mauer_backstein": (0.55, 0.25, 0.17, 1), "mauer_backstein_hell": (0.72, 0.47, 0.34, 1),
          "dach_ziegel": (0.45, 0.16, 0.11, 1), "fenster": (0.08, 0.09, 0.11, 1), "tuer": (0.3, 0.2, 0.12, 1),
          "rahmen": (0.29, 0.23, 0.17, 1), "glas": (0.12, 0.16, 0.16, 1), "werkstein": (0.6, 0.58, 0.54, 1),
          "mauer_sockel": (0.38, 0.18, 0.13, 1)}
for o in obs:
    o.color = farben.get(o.get("material", ""), (0.7, 0.7, 0.7, 1))
pts = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
mitte = (mn + mx) / 2
radius = (mx - mn).length * 0.75
cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))
bpy.context.collection.objects.link(cam)
cam.location = mitte + Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el))) * radius * 1.6
cam.rotation_euler = (mitte - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 35
sc = bpy.context.scene
sc.camera = cam
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.color_type = "OBJECT"
sc.display.shading.light = "STUDIO"
sc.display.shading.show_cavity = True
sc.render.resolution_x, sc.render.resolution_y = 1400, 900
sc.render.filepath = png
bpy.ops.render.render(write_still=True)
print("HUSUM-VORSCHAU", png, "Ausdehnung", tuple(round(v, 1) for v in (mx - mn)))
