import unreal
from pathlib import Path
mat = unreal.EditorAssetLibrary.load_asset('/Game/VFX/Waterfall/Materials/M_Waterfall')
lines = []
for expr in unreal.MaterialEditingLibrary.get_material_expressions(mat):
    lines.append(expr.get_name() + ': ' + str(unreal.MaterialEditingLibrary.get_expression_input_names(expr)))
for name in ['MaterialEditingLibrary.set_material_instance_parent', 'MaterialInstanceConstantFactoryNew', 'MaterialExpressionConstant2Vector']:
    obj = unreal
    try:
        for p in name.split('.'):
            obj = getattr(obj,p)
        lines.append(name + ': ' + str(obj.__doc__))
    except Exception as e: lines.append(str(e))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallMaterialProbe.txt').write_text('\n'.join(lines),encoding='utf-8')
