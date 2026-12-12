import unreal
from pathlib import Path

names = [
    'MaterialEditingLibrary.create_material_expression',
    'MaterialEditingLibrary.connect_material_expressions',
    'MaterialEditingLibrary.connect_material_property',
    'MaterialEditingLibrary.recompile_material',
    'EditorAssetLibrary.save_loaded_asset',
    'SubobjectDataSubsystem.add_new_subobject',
    'SubobjectDataSubsystem.attach_subobject',
    'SubobjectDataSubsystem.k2_gather_subobject_data_for_blueprint',
    'BlueprintEditorLibrary.add_member_variable',
]
lines = []
for name in names:
    obj = unreal
    try:
        for part in name.split('.'):
            obj = getattr(obj, part)
        lines.append(name + '\n' + str(obj.__doc__))
    except Exception as exc:
        lines.append(name + ': ' + str(exc))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallProbe.txt').write_text('\n\n'.join(lines), encoding='utf-8')
