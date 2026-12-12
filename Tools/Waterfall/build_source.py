import bpy
import math
import os
import random

ROOT = r'C:\Users\Niyazi\KutunYukselisi\Content\VFX\Waterfall'
MESH = os.path.join(ROOT, 'Meshes', 'Source')
TEX = os.path.join(ROOT, 'Textures', 'Source')
os.makedirs(MESH, exist_ok=True)
os.makedirs(TEX, exist_ok=True)
random.seed(42)

def export_mesh(name, verts, faces, uvs):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    uv_layer = mesh.uv_layers.new(name='UVMap')
    for poly in mesh.polygons:
        for loop in poly.loop_indices:
            uv_layer.data[loop].uv = uvs[mesh.loops[loop].vertex_index]
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(MESH, name + '.fbx'), use_selection=True,
                          global_scale=.01, apply_unit_scale=True, axis_forward='-Y', axis_up='Z',
                          use_mesh_modifiers=True, bake_anim=False, add_leaf_bones=False)

# The front-facing water sheet bends over a lip, then follows a softly varied silhouette.
cols, rows = 16, 18
verts, uvs, faces = [], [], []
for j in range(rows + 1):
    t = j / rows
    z = 640 * (1 - t)
    y = 74 * math.exp(-t * 20) - 12 * t
    for i in range(cols + 1):
        u = i / cols
        side = 1 if u > .5 else -1
        edge = 1 - .075 * math.sin(t * 5.4 + side) - .045 * math.sin(t * 14 + side * 2.1)
        x = (u - .5) * 400 * edge
        z2 = z + (5 * math.sin(u * 16 + t * 10)) * (t ** 2)
        verts.append((x, y + 4 * math.sin(u * 23 + t * 15), z2))
        uvs.append((u, 1.0 - t * 2.3))
for j in range(rows):
    for i in range(cols):
        a = j * (cols + 1) + i
        faces.append((a, a + 1, a + cols + 2, a + cols + 1))
export_mesh('SM_Waterfall', verts, faces, uvs)

# A radial, irregular pool with a denser center and broad shoreline.
rings, segments = 7, 48
verts, uvs, faces = [], [], []
for r in range(rings + 1):
    q = r / rings
    for i in range(segments):
        a = 2 * math.pi * i / segments
        variation = 1 + .10 * math.sin(a * 5 + .4) + .06 * math.sin(a * 9 - .7) + .035 * math.sin(a * 17)
        x = math.cos(a) * 340 * q * variation
        y = math.sin(a) * 260 * q * variation
        z = 3 + 6 * (1 - q) ** 2
        verts.append((x, y, z))
        uvs.append((.5 + x / 800, .5 + y / 650))
for r in range(rings):
    for i in range(segments):
        a = r * segments + i
        b = r * segments + (i + 1) % segments
        c = (r + 1) * segments + (i + 1) % segments
        d = (r + 1) * segments + i
        faces.append((a, b, c, d))
export_mesh('SM_Waterfall_Pool', verts, faces, uvs)

def noise(x, y):
    return .5 + .22 * math.sin(x * .055 + 2.2 * math.sin(y * .022)) * math.sin(y * .090) + .16 * math.sin(x * .13 + y * .020) * math.sin(y * .19)

def save_image(name, fn):
    image = bpy.data.images.new(name, width=512, height=512, alpha=True, float_buffer=False)
    pixels = [0.0] * (512 * 512 * 4)
    for y in range(512):
        for x in range(512):
            c = fn(x, y)
            p = (y * 512 + x) * 4
            pixels[p:p+4] = c
    image.pixels = pixels
    image.filepath_raw = os.path.join(TEX, name + '.png')
    image.file_format = 'PNG'
    image.save()
    bpy.data.images.remove(image)

def flow(x, y):
    n = noise(x, y)
    streak = math.sin(x * .10 + .8 * math.sin(y * .013) + .4 * math.sin(y * .035)) ** 16
    wide = math.sin(x * .038 + .35 * math.sin(y * .018)) ** 12
    pulse = .68 + .32 * math.sin(y * .012 + x * .037)
    foam = max(0, min(1, .14 * n + .78 * streak * pulse + .30 * wide))
    return (foam, foam, foam, 1.0)

def normal(x, y):
    dx = noise((x+2)%512, y) - noise((x-2)%512, y)
    dy = noise(x, (y+2)%512) - noise(x, (y-2)%512)
    nx, ny = -dx * 1.6, -dy * 1.6
    nz = math.sqrt(max(.001, 1 - nx*nx - ny*ny))
    return ((nx+1)/2, (ny+1)/2, (nz+1)/2, 1)

def foam(x, y):
    n = noise(x * 2.1, y * 1.7)
    v = max(0, min(1, (n - .31) * 2.8))
    return (v, v, v, 1)

save_image('T_Waterfall_Flow', flow)
save_image('T_Waterfall_Normal', normal)
save_image('T_Waterfall_FoamNoise', foam)
print('Waterfall source meshes and textures written to', ROOT)
