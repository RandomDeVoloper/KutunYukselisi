import unreal
import traceback
from pathlib import Path

log = Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallEffectPlacementLog.txt')
lines = []
try:
    bp = unreal.EditorAssetLibrary.load_asset('/Game/VFX/Waterfall/Blueprints/BP_Waterfall')
    subsystem = unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    library = unreal.SubobjectDataBlueprintFunctionLibrary
    targets = {'SplashFX': 100, 'FoamFX': 90, 'MistFX': 130, 'DropletsFX': 100}
    for handle in subsystem.k2_gather_subobject_data_for_blueprint(bp):
        component = library.get_object(library.get_data(handle))
        name = component.get_name()
        if name in targets:
            component.set_editor_property('relative_location', unreal.Vector(0, 0, targets[name]))
            lines.append(f'{name}: {targets[name]} cm')
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    lines.append('saved')
except Exception:
    lines.append(traceback.format_exc())
log.write_text('\n'.join(lines), encoding='utf-8')
