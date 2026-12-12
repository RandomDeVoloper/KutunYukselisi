import unreal
from pathlib import Path
lib=unreal.SubobjectDataBlueprintFunctionLibrary
sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
lines=[]
for thing,names in [(lib,['get_object','get_data','get_handle','get_root_handle']),
                    (sub,['k2_gather_subobject_data_for_blueprint','add_new_subobject','rename_subobject','attach_subobject'])]:
    for name in names:
        try: lines.append(name+'\n'+str(getattr(thing,name).__doc__))
        except Exception as e: lines.append(name+': '+str(e))
bp=unreal.EditorAssetLibrary.load_asset('/Game/VFX/Waterfall/Blueprints/BP_Waterfall')
handles=sub.k2_gather_subobject_data_for_blueprint(bp)
lines.append('handles='+str(handles))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallSubobjectProbe.txt').write_text('\n'.join(lines),encoding='utf-8')
