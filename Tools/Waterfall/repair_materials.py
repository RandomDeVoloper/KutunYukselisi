import unreal
from pathlib import Path

base = '/Game/VFX/Waterfall/Materials/'
log = []
for material_name in ['M_Waterfall', 'M_Waterfall_Pool']:
    mat = unreal.EditorAssetLibrary.load_asset(base + material_name)
    expressions = {e.get_name(): e for e in unreal.MaterialEditingLibrary.get_material_expressions(mat)}
    def connect(a,b):
        ok = unreal.MaterialEditingLibrary.connect_material_expressions(expressions[a], '', expressions[b], '')
        log.append('%s %s -> %s: %s' % (material_name,a,b,ok))
    if material_name == 'M_Waterfall':
        for a,b in [
            ('MaterialExpressionTextureSample_0','MaterialExpressionComponentMask_0'),
            ('MaterialExpressionSubtract_1','MaterialExpressionSaturate_0'),
            ('MaterialExpressionTextureCoordinate_0','MaterialExpressionComponentMask_1'),
            ('MaterialExpressionSubtract_2','MaterialExpressionAbs_0'),
            ('MaterialExpressionMultiply_4','MaterialExpressionOneMinus_0'),
            ('MaterialExpressionOneMinus_0','MaterialExpressionSaturate_1')]:
            connect(a,b)
    else:
        for a,b in [
            ('MaterialExpressionSubtract_0','MaterialExpressionLength_0'),
            ('MaterialExpressionSubtract_1','MaterialExpressionSine_0'),
            ('MaterialExpressionMultiply_2','MaterialExpressionSaturate_0'),
            ('MaterialExpressionMultiply_3','MaterialExpressionOneMinus_0'),
            ('MaterialExpressionOneMinus_0','MaterialExpressionSaturate_1')]:
            connect(a,b)
    errors = unreal.MaterialEditingLibrary.recompile_material(mat)
    log.append(material_name + ' errors: ' + str(errors))
    unreal.EditorAssetLibrary.save_loaded_asset(mat)
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallRepairLog.txt').write_text('\n'.join(log), encoding='utf-8')
