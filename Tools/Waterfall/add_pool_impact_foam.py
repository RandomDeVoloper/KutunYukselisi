import unreal
import traceback
from pathlib import Path

LOG = Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallImpactFoamLog.txt')
lines = []
def log(x):
    lines.append(str(x))
    LOG.write_text('\n'.join(lines), encoding='utf-8')

def add(material, cls, x, y, **props):
    result = unreal.MaterialEditingLibrary.create_material_expression(material, getattr(unreal, 'MaterialExpression' + cls), x, y)
    for key, value in props.items():
        result.set_editor_property(key, value)
    return result

def link(a, b, input_name, output_name=''):
    log(f'{a.get_name()} -> {b.get_name()}.{input_name}: ' + str(unreal.MaterialEditingLibrary.connect_material_expressions(a, output_name, b, input_name)))

try:
    material = unreal.EditorAssetLibrary.load_asset('/Game/VFX/Waterfall/Materials/M_Waterfall_Pool')
    nodes = {e.get_name(): e for e in unreal.MaterialEditingLibrary.get_material_expressions(material)}
    radial = nodes['MaterialExpressionLength_0']
    noise = nodes['MaterialExpressionTextureSample_1']
    old_ring = nodes['MaterialExpressionSaturate_0']
    blend = nodes['MaterialExpressionLinearInterpolate_0']
    radius = add(material, 'Multiply', 900, 1400)
    radius_gain = add(material, 'Constant', 700, 1500, r=3.4)
    link(radial, radius, 'A')
    link(radius_gain, radius, 'B')
    edge = add(material, 'OneMinus', 1100, 1400)
    link(radius, edge, 'Input')
    noisy = add(material, 'Multiply', 900, 1700)
    noise_gain = add(material, 'Constant', 700, 1800, r=0.38)
    link(noise, noisy, 'A', 'R')
    link(noise_gain, noisy, 'B')
    combined = add(material, 'Add', 1300, 1400)
    link(edge, combined, 'A')
    link(noisy, combined, 'B')
    center = add(material, 'Saturate', 1500, 1400)
    link(combined, center, 'Input')
    foam_gain = add(material, 'Multiply', 1700, 1400)
    link(center, foam_gain, 'A')
    link(add(material, 'Constant', 1500, 1600, r=0.9), foam_gain, 'B')
    max_foam = add(material, 'Max', 1900, 1200)
    link(old_ring, max_foam, 'A')
    link(foam_gain, max_foam, 'B')
    link(max_foam, blend, 'Alpha')
    log('compile: ' + str(unreal.MaterialEditingLibrary.recompile_material(material)))
    unreal.EditorAssetLibrary.save_loaded_asset(material)
    log('saved')
except Exception:
    log(traceback.format_exc())
