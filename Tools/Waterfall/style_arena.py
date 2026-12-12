import unreal
import traceback
from pathlib import Path

BASE = '/Game/VFX/Waterfall'
LOG = Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallArenaStyleLog.txt')
lines = []

def log(value):
    lines.append(str(value))
    LOG.write_text('\n'.join(lines), encoding='utf-8')

def expressions(material):
    return {item.get_name(): item for item in unreal.MaterialEditingLibrary.get_material_expressions(material)}

def connect(a, b, input_name, output_name=''):
    result = unreal.MaterialEditingLibrary.connect_material_expressions(a, output_name, b, input_name)
    log(f'{a.get_name()} -> {b.get_name()}.{input_name}: {result}')

try:
    for stem, glow, opacity in [('Waterfall', 0.58, 0.82), ('Waterfall_Pool', 0.26, 0.77)]:
        material = unreal.EditorAssetLibrary.load_asset(f'{BASE}/Materials/M_{stem}')
        nodes = expressions(material)
        lerp = nodes['MaterialExpressionLinearInterpolate_0']
        strength = next((v for v in nodes.values() if isinstance(v, unreal.MaterialExpressionScalarParameter) and v.get_editor_property('parameter_name') == 'AmbientWater'), None)
        if strength is None:
            strength = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionScalarParameter, 1350, 200)
            strength.set_editor_property('parameter_name', 'AmbientWater')
        strength.set_editor_property('default_value', glow)
        multiply = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionMultiply, 1550, 200)
        connect(lerp, multiply, 'A')
        connect(strength, multiply, 'B')
        log(f'{stem} emissive: {unreal.MaterialEditingLibrary.connect_material_property(multiply, "", unreal.MaterialProperty.MP_EMISSIVE_COLOR)}')
        if stem == 'Waterfall':
            nodes['MaterialExpressionConstant_6'].set_editor_property('r', 0.55)
            nodes['MaterialExpressionConstant_7'].set_editor_property('r', 2.8)
            foam_noise = nodes['MaterialExpressionMultiply_2']
            flow_mix = nodes['MaterialExpressionMultiply_3']
            offset = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionAdd, -80, -130)
            bias = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant, -300, -170)
            bias.set_editor_property('r', 0.55)
            connect(foam_noise, offset, 'A')
            connect(bias, offset, 'B')
            connect(offset, flow_mix, 'B')
        else:
            foam = nodes['MaterialExpressionTextureSample_1']
            phase = nodes['MaterialExpressionSubtract_1']
            sine = nodes['MaterialExpressionSine_0']
            warp = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionMultiply, 20, 1000)
            warp_strength = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionConstant, -200, 1150)
            warp_strength.set_editor_property('r', 5.0)
            warped_phase = unreal.MaterialEditingLibrary.create_material_expression(material, unreal.MaterialExpressionAdd, 240, 900)
            connect(foam, warp, 'A', 'R')
            connect(warp_strength, warp, 'B')
            connect(phase, warped_phase, 'A')
            connect(warp, warped_phase, 'B')
            connect(warped_phase, sine, '')
        log(f'{stem} compile: {unreal.MaterialEditingLibrary.recompile_material(material)}')
        unreal.EditorAssetLibrary.save_loaded_asset(material)
        instance = unreal.EditorAssetLibrary.load_asset(f'{BASE}/MaterialInstances/MI_{stem}')
        unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(instance, 'AmbientWater', glow)
        unreal.MaterialEditingLibrary.set_material_instance_scalar_parameter_value(instance, 'Opacity', opacity)
        unreal.EditorAssetLibrary.save_loaded_asset(instance)
        log(f'{stem} saved')
except Exception:
    log(traceback.format_exc())
