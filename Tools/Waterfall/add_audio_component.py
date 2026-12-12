import unreal
import traceback
from pathlib import Path

base='/Game/VFX/Waterfall'
path=Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallAudioComponentLog.txt')
lines=[]
def report(s):
    lines.append(str(s)); path.write_text('\n'.join(lines),encoding='utf-8')
try:
    bp=unreal.EditorAssetLibrary.load_asset(base+'/Blueprints/BP_Waterfall')
    sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    lib=unreal.SubobjectDataBlueprintFunctionLibrary
    handles=sub.k2_gather_subobject_data_for_blueprint(bp)
    present=[lib.get_object(lib.get_data(h)).get_name() for h in handles]
    if not any('WaterAudio' in p for p in present):
        p=unreal.AddNewSubobjectParams()
        p.blueprint_context=bp
        p.parent_handle=handles[1]
        p.new_class=unreal.AudioComponent
        h,reason=sub.add_new_subobject(p)
        report('add: '+str(reason))
        report('rename: '+str(sub.rename_subobject(h,'WaterAudio')))
        c=lib.get_object(lib.get_data(h))
        c.set_editor_property('sound',unreal.EditorAssetLibrary.load_asset(base+'/Audio/SW_Waterfall_Loop'))
        c.set_editor_property('auto_activate',True)
        c.set_editor_property('relative_location',unreal.Vector(0,0,100))
        report('sound and activation set')
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    report('Blueprint saved')
except Exception:
    report(traceback.format_exc())
