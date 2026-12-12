import unreal
import traceback
from pathlib import Path

BASE = '/Game/VFX/Waterfall'
LOG = Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallBuildLog.txt')
reports = []

def report(message):
    reports.append(str(message))
    LOG.write_text('\n'.join(reports), encoding='utf-8')

def node(mat, kind, x, y, **props):
    cls = getattr(unreal, 'MaterialExpression' + kind)
    obj = unreal.MaterialEditingLibrary.create_material_expression(mat, cls, x, y)
    for key, value in props.items():
        obj.set_editor_property(key, value)
    return obj

def link(a, b, inp, out=''):
    ok = unreal.MaterialEditingLibrary.connect_material_expressions(a, out, b, inp)
    if not ok:
        report('Connection failed: %s -> %s.%s' % (a.get_name(), b.get_name(), inp))

def output(a, prop, out=''):
    ok = unreal.MaterialEditingLibrary.connect_material_property(a, out, prop)
    if not ok:
        report('Output failed: %s -> %s' % (a.get_name(), prop))

def scalar(mat, name, value, x, y):
    return node(mat, 'ScalarParameter', x, y, parameter_name=name, default_value=value)

def color(mat, name, rgba, x, y):
    return node(mat, 'VectorParameter', x, y, parameter_name=name,
                default_value=unreal.LinearColor(*rgba))

def texture(mat, texname, x, y, normal=False):
    tex = unreal.EditorAssetLibrary.load_asset(BASE + '/Textures/T_Waterfall_' + texname)
    s = node(mat, 'TextureSample', x, y, texture=tex)
    if normal:
        s.set_editor_property('sampler_type', unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
    return s

def create_material(name):
    path = BASE + '/Materials/' + name
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        raise RuntimeError('Refusing to overwrite existing ' + path)
    mat = unreal.AssetToolsHelpers.get_asset_tools().create_asset(
        name, BASE + '/Materials', unreal.Material, unreal.MaterialFactoryNew())
    mat.set_editor_property('blend_mode', unreal.BlendMode.BLEND_TRANSLUCENT)
    mat.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_UNLIT)
    mat.set_editor_property('two_sided', True)
    return mat

def create_waterfall():
    mat = create_material('M_Waterfall')
    uv = node(mat, 'TextureCoordinate', -1500, 0)
    speed = scalar(mat, 'FlowSpeed', .35, -1500, 280)
    neg = node(mat, 'Multiply', -1270, 280)
    link(speed, neg, 'A')
    link(node(mat, 'Constant', -1500, 420, r=-1.0), neg, 'B')
    zero = node(mat, 'Constant', -1270, 450, r=0.0)
    vector = node(mat, 'AppendVector', -1040, 280)
    link(zero, vector, 'A')
    link(neg, vector, 'B')
    pan = node(mat, 'Panner', -800, 0)
    link(uv, pan, 'Coordinate')
    link(vector, pan, 'Speed')

    normal_pan = node(mat, 'Panner', -800, 620, speed_x=.045, speed_y=-.21)
    link(uv, normal_pan, 'Coordinate')
    normal = texture(mat, 'Normal', -570, 620, True)
    link(normal_pan, normal, 'UVs')
    nr = node(mat, 'ComponentMask', -330, 700, r=True, g=False, b=False, a=False)
    link(normal, nr, 'Input')
    centered = node(mat, 'Subtract', -110, 700)
    link(nr, centered, 'A')
    link(node(mat, 'Constant', -330, 850, r=.5), centered, 'B')
    distortion = scalar(mat, 'Distortion', .025, -330, 990)
    offset = node(mat, 'Multiply', 110, 700)
    link(centered, offset, 'A')
    link(distortion, offset, 'B')
    offset_uv = node(mat, 'AppendVector', 330, 700)
    link(offset, offset_uv, 'A')
    link(zero, offset_uv, 'B')
    distorted_uv = node(mat, 'Add', 550, 160)
    link(pan, distorted_uv, 'A')
    link(offset_uv, distorted_uv, 'B')
    flow = texture(mat, 'Flow', 780, 30)
    link(distorted_uv, flow, 'UVs')

    pan_fast = node(mat, 'Panner', -800, -420, speed_x=.015, speed_y=-.63)
    link(uv, pan_fast, 'Coordinate')
    noise = texture(mat, 'FoamNoise', -570, -420)
    link(pan_fast, noise, 'UVs')
    noise_gain = scalar(mat, 'FoamIntensity', 1.25, -330, -240)
    noise_mul = node(mat, 'Multiply', -110, -420)
    link(noise, noise_mul, 'A', 'R')
    link(noise_gain, noise_mul, 'B')
    flow_mul = node(mat, 'Multiply', 1010, 30)
    link(flow, flow_mul, 'A', 'R')
    link(noise_mul, flow_mul, 'B')
    burn = node(mat, 'Subtract', 1220, 30)
    link(flow_mul, burn, 'A')
    link(node(mat, 'Constant', 1000, 260, r=.16), burn, 'B')
    burn_sat = node(mat, 'Saturate', 1430, 30)
    link(burn, burn_sat, 'Input')
    base = color(mat, 'WaterColor', (.025, .68, .64, 1), 1000, -370)
    foam_color = color(mat, 'FoamColor', (.78, 1.0, .94, 1), 1200, -370)
    blend = node(mat, 'LinearInterpolate', 1640, -200)
    link(base, blend, 'A')
    link(foam_color, blend, 'B')
    link(burn_sat, blend, 'Alpha')
    output(blend, unreal.MaterialProperty.MP_EMISSIVE_COLOR)

    umask = node(mat, 'ComponentMask', -1280, 1050, r=True, g=False, b=False, a=False)
    link(uv, umask, 'Input')
    edge_center = node(mat, 'Subtract', -1050, 1050)
    link(umask, edge_center, 'A')
    link(node(mat, 'Constant', -1280, 1190, r=.5), edge_center, 'B')
    edge_abs = node(mat, 'Abs', -840, 1050)
    link(edge_center, edge_abs, 'Input')
    edge_gain = node(mat, 'Multiply', -620, 1050)
    link(edge_abs, edge_gain, 'A')
    link(node(mat, 'Constant', -840, 1200, r=2.15), edge_gain, 'B')
    edge = node(mat, 'OneMinus', -400, 1050)
    link(edge_gain, edge, 'Input')
    edge_sat = node(mat, 'Saturate', -180, 1050)
    link(edge, edge_sat, 'Input')
    alpha_param = scalar(mat, 'Opacity', .90, -180, 1250)
    alpha = node(mat, 'Multiply', 40, 1050)
    link(edge_sat, alpha, 'A')
    link(alpha_param, alpha, 'B')
    output(alpha, unreal.MaterialProperty.MP_OPACITY)
    errors = unreal.MaterialEditingLibrary.recompile_material(mat)
    report('M_Waterfall compile: ' + str(errors))
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    return mat

def create_pool():
    mat = create_material('M_Waterfall_Pool')
    uv = node(mat, 'TextureCoordinate', -1200, 0)
    pan = node(mat, 'Panner', -950, 0, speed_x=.11, speed_y=-.07)
    link(uv, pan, 'Coordinate')
    normal = texture(mat, 'Normal', -700, 0, True)
    link(pan, normal, 'UVs')
    foam = texture(mat, 'FoamNoise', -700, -380)
    link(pan, foam, 'UVs')
    half = node(mat, 'Constant2Vector', -950, 350)
    half.set_editor_property('r', .5)
    half.set_editor_property('g', .5)
    radial_uv = node(mat, 'Subtract', -700, 350)
    link(uv, radial_uv, 'A')
    link(half, radial_uv, 'B')
    length = node(mat, 'Length', -460, 350)
    link(radial_uv, length, 'Input')
    frequency = scalar(mat, 'WaveFrequency', 52, -450, 530)
    wave_phase = node(mat, 'Multiply', -210, 350)
    link(length, wave_phase, 'A')
    link(frequency, wave_phase, 'B')
    time = node(mat, 'Time', -450, 800)
    speed = scalar(mat, 'WaveSpeed', 1.0, -210, 800)
    moving = node(mat, 'Multiply', 10, 700)
    link(time, moving, 'A')
    link(speed, moving, 'B')
    phase = node(mat, 'Subtract', 220, 350)
    link(wave_phase, phase, 'A')
    link(moving, phase, 'B')
    sine = node(mat, 'Sine', 440, 350)
    link(phase, sine, 'Input')
    amplitude = node(mat, 'Multiply', 650, 350)
    link(sine, amplitude, 'A')
    link(foam, amplitude, 'B', 'R')
    ring = node(mat, 'Saturate', 860, 350)
    link(amplitude, ring, 'Input')
    base = color(mat, 'WaterColor', (.02, .48, .48, 1), 700, -350)
    foamcolor = color(mat, 'FoamColor', (.75, .97, .90, 1), 900, -350)
    blend = node(mat, 'LinearInterpolate', 1100, -80)
    link(base, blend, 'A')
    link(foamcolor, blend, 'B')
    link(ring, blend, 'Alpha')
    output(blend, unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    edge_scale = node(mat, 'Multiply', -210, 1050)
    link(length, edge_scale, 'A')
    link(node(mat, 'Constant', -450, 1200, r=1.75), edge_scale, 'B')
    edge = node(mat, 'OneMinus', 0, 1050)
    link(edge_scale, edge, 'Input')
    edge_sat = node(mat, 'Saturate', 220, 1050)
    link(edge, edge_sat, 'Input')
    opacity = scalar(mat, 'Opacity', .9, 220, 1200)
    alpha = node(mat, 'Multiply', 440, 1050)
    link(edge_sat, alpha, 'A')
    link(opacity, alpha, 'B')
    output(alpha, unreal.MaterialProperty.MP_OPACITY)
    errors = unreal.MaterialEditingLibrary.recompile_material(mat)
    report('M_Waterfall_Pool compile: ' + str(errors))
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
    return mat

try:
    waterfall = create_waterfall()
    pool = create_pool()
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    for name, parent in [('MI_Waterfall', waterfall), ('MI_Waterfall_Pool', pool)]:
        factory = unreal.MaterialInstanceConstantFactoryNew()
        factory.set_editor_property('initial_parent', parent)
        mi = tools.create_asset(name, BASE + '/MaterialInstances', unreal.MaterialInstanceConstant, factory)
        unreal.EditorAssetLibrary.save_loaded_asset(mi)
        report(name + ' created')
    for meshname, miname in [('SM_Waterfall', 'MI_Waterfall'), ('SM_Waterfall_Pool', 'MI_Waterfall_Pool')]:
        mesh = unreal.EditorAssetLibrary.load_asset(BASE + '/Meshes/' + meshname)
        mi = unreal.EditorAssetLibrary.load_asset(BASE + '/MaterialInstances/' + miname)
        mesh.set_material(0, mi)
        unreal.EditorAssetLibrary.save_loaded_asset(mesh)
        report(meshname + ' material assigned')
except Exception:
    report(traceback.format_exc())
