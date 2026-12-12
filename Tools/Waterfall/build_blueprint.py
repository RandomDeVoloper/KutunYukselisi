import unreal
import traceback
from pathlib import Path

base='/Game/VFX/Waterfall'
path=Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallBlueprintBuild.txt')
lines=[]
def report(s):
    lines.append(str(s)); path.write_text('\n'.join(lines),encoding='utf-8')
try:
    bp=unreal.EditorAssetLibrary.load_asset(base+'/Blueprints/BP_Waterfall')
    sub=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    lib=unreal.SubobjectDataBlueprintFunctionLibrary
    handles=sub.k2_gather_subobject_data_for_blueprint(bp)
    for i,h in enumerate(handles):
        data=lib.get_data(h)
        report('existing %d: %s' % (i,lib.get_object(data)))
    root=handles[-1]
    existing_names=[str(lib.get_object(lib.get_data(h)).get_name()) for h in handles]
    for name,asset in [('WaterfallMesh','SM_Waterfall'),('PoolMesh','SM_Waterfall_Pool')]:
        if any(name in item for item in existing_names):
            report(name+' already present')
            continue
        params=unreal.AddNewSubobjectParams()
        params.blueprint_context=bp
        params.parent_handle=root
        params.new_class=unreal.StaticMeshComponent
        handle,fail=sub.add_new_subobject(params)
        report(name+' add: '+str(fail))
        report(name+' rename: '+str(sub.rename_subobject(handle,unreal.Text(name))))
        component=lib.get_object(lib.get_data(handle))
        report(name+' object: '+str(component))
        component.set_editor_property('static_mesh',unreal.EditorAssetLibrary.load_asset(base+'/Meshes/'+asset))
        component.set_editor_property('cast_shadow',False)
        component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
        if name=='PoolMesh':
            component.set_editor_property('relative_location',unreal.Vector(0,0,0))
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    report('Blueprint saved')
except Exception:
    report(traceback.format_exc())
