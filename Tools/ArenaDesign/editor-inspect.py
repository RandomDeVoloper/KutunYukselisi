import unreal, json, traceback
from pathlib import Path
out=Path(r'C:/Users/Niyazi/KutunYukselisi/Tools/ArenaDesign/editor-inspect.json')
try:
    es=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    world=unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world()
    data={'world':world.get_path_name(),'project':unreal.Paths.project_dir(),'actors':[]}
    for a in es.get_all_level_actors():
        if any(t in a.get_actor_label().lower() for t in ['sun','sky','fog','postprocess','a1_']):
            row={'path':a.get_path_name(),'label':a.get_actor_label(),'class':a.get_class().get_name(),'location':str(a.get_actor_location()),'components':[]}
            for c in a.get_components_by_class(unreal.ActorComponent):
                row['components'].append({'path':c.get_path_name(),'class':c.get_class().get_name()})
            data['actors'].append(row)
    mat=unreal.load_asset('/DaySequence/M_24HrSky')
    data['expressions']=[]
    for e in unreal.MaterialEditingLibrary.get_material_expressions(mat):
        row={'name':e.get_name(),'class':e.get_class().get_name()}
        for p in ['parameter_name','material_function','default_value','description']:
            try:row[p]=str(e.get_editor_property(p))
            except:pass
        data['expressions'].append(row)
    out.write_text(json.dumps(data,indent=2),encoding='utf-8')
except:
    out.write_text(traceback.format_exc(),encoding='utf-8')
