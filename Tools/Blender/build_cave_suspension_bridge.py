"""Build the cave-to-first-island bridge. Dimensions are centimeters.

blender -b --python build_cave_suspension_bridge.py -- OUTPUT.fbx
"""

import math
import random
import sys

import bpy


output_path = sys.argv[sys.argv.index("--") + 1]
name = "SM_Cave_Suspension_Bridge"
length = 4600.0
drop = -440.0
sag = 120.0
width = 430.0

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.context.scene.unit_settings.system = "METRIC"
bpy.context.scene.unit_settings.scale_length = 0.01
bpy.context.scene.unit_settings.length_unit = "CENTIMETERS"

wood = bpy.data.materials.new("BridgeWeatheredWood")
rope = bpy.data.materials.new("BridgeDarkRope")
verts, faces, material_ids = [], [], []


def deck_z(u):
    t = u / length
    return drop * t - 4.0 * sag * t * (1.0 - t)


def quad(points, material_id):
    base = len(verts)
    verts.extend(points)
    faces.append(tuple(range(base, base + 4)))
    material_ids.append(material_id)


def box(x0, x1, u0, u1, z0, z1, material_id):
    y0, y1 = -u0, -u1
    a, b, c, d = (x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)
    e, f, g, h = (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)
    for q in ((a, d, c, b), (e, f, g, h), (a, b, f, e),
              (b, c, g, f), (c, d, h, g), (d, a, e, h)):
        quad(q, material_id)


def tube(points, radius, material_id):
    sides = 8
    rings = []
    for x, u, z in points:
        ring = []
        for k in range(sides):
            angle = 2.0 * math.pi * k / sides
            ring.append((x + math.cos(angle) * radius,
                         -u, z + math.sin(angle) * radius))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        for k in range(sides):
            quad((a[k], a[(k + 1) % sides], b[(k + 1) % sides], b[k]),
                 material_id)


random.seed(91)
plank_count = 43
plank_pitch = length / plank_count
for i in range(plank_count):
    u = (i + 0.5) * plank_pitch
    plank_length = plank_pitch * random.uniform(0.84, 0.92)
    half_width = width * 0.5 + random.uniform(-13, 13)
    z = deck_z(u)
    box(-half_width, half_width, u - plank_length * 0.5,
        u + plank_length * 0.5, z - 13, z + 10, 0)

for side in (-1, 1):
    x = side * (width * 0.5 - 26)
    rail = []
    low_rail = []
    under_rope = []
    for i in range(31):
        u = length * i / 30
        z = deck_z(u)
        rail.append((x, u, z + 135))
        low_rail.append((x, u, z + 77))
        under_rope.append((side * 120, u, z - 45))
    tube(rail, 10, 1)
    tube(low_rail, 8, 1)
    tube(under_rope, 10, 1)
    for i in range(0, 31, 3):
        u = length * i / 30
        z = deck_z(u)
        box(x - 9, x + 9, u - 10, u + 10, z - 25, z + 150, 0)
        tube([(x, u, z + 15), (x, u, z + 135)], 5, 1)

mesh = bpy.data.meshes.new(name)
mesh.from_pydata(verts, [], faces)
mesh.materials.append(wood)
mesh.materials.append(rope)
mesh.update()
obj = bpy.data.objects.new(name, mesh)
bpy.context.collection.objects.link(obj)
for polygon, material_id in zip(mesh.polygons, material_ids):
    polygon.material_index = material_id


def collision_segment(index, u0, u1):
    top0, top1 = deck_z(u0) + 11, deck_z(u1) + 11
    half = width * 0.5 - 18
    y0, y1 = -u0, -u1
    points = [(-half, y0, top0 - 35), (half, y0, top0 - 35),
              (half, y1, top1 - 35), (-half, y1, top1 - 35),
              (-half, y0, top0), (half, y0, top0),
              (half, y1, top1), (-half, y1, top1)]
    polygons = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
                (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    collision = bpy.data.meshes.new("Collision")
    collision.from_pydata(points, [], polygons)
    collision.update()
    collision_obj = bpy.data.objects.new(f"UCX_{name}_{index:02d}", collision)
    bpy.context.collection.objects.link(collision_obj)


for i in range(20):
    collision_segment(i, length * i / 20, length * (i + 1) / 20)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.export_scene.fbx(filepath=output_path, use_selection=True,
                         object_types={"MESH"}, apply_unit_scale=True,
                         apply_scale_options="FBX_SCALE_ALL",
                         axis_forward="X", axis_up="Z", add_leaf_bones=False)
print(f"Exported {name}: {length} cm, drop {drop} cm")
