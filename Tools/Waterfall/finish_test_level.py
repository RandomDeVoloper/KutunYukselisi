import unreal
from pathlib import Path

mat=unreal.EditorAssetLibrary.load_asset('/Game/VFX/Waterfall/Materials/M_Waterfall_TestFloor')
lines=[]
for actor in unreal.EditorLevelLibrary.get_all_level_actors():
    if actor.get_actor_label()=='Waterfall_Test_Floor':
        component=actor.get_component_by_class(unreal.StaticMeshComponent)
        component.set_material(0,mat)
        lines.append('floor material assigned')
level=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
lines.append('level saved: '+str(level.save_current_level()))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallTestLevelLog.txt').write_text('\n'.join(lines),encoding='utf-8')
