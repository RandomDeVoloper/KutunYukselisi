import unreal
import traceback
from pathlib import Path

base='/Game/VFX/Waterfall'
path=Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallNiagaraComponents.txt')
lines=[]
def report(s):
    lines.append(str(s)); path.write_text('\n'.join(lines),encoding='utf-8')
try:
    bp=unreal.EditorAssetLibrary.load_asset(base+'/Blueprints/BP_Waterfall')
    sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    lib=unreal.SubobjectDataBlueprintFunctionLibrary
    handles=sub.k2_gather_subobject_data_for_blueprint(bp)
    root=handles[1]
    present=[lib.get_object(lib.get_data(h)).get_name() for h in handles]
    for name in ['Splash','Foam','Mist','Droplets']:
        compname=name+'FX'
        if any(compname in p for p in present):
            report(compname+' exists'); continue
        p=unreal.AddNewSubobjectParams()
        p.blueprint_context=bp
        p.parent_handle=root
        p.new_class=unreal.NiagaraComponent
        h,reason=sub.add_new_subobject(p)
        report(compname+' add: '+str(reason))
        sub.rename_subobject(h,compname)
        c=lib.get_object(lib.get_data(h))
        system=unreal.EditorAssetLibrary.load_asset(base+'/Niagara/NS_Waterfall_'+name)
        report(compname+' object '+str(c))
        c.set_asset(system)
        c.set_editor_property('auto_activate',True)
        c.set_editor_property('relative_location',unreal.Vector(0,0,20))
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    report('Blueprint saved')
except Exception:
    report(traceback.format_exc())
