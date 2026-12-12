import unreal
from pathlib import Path

names = ['AddNewSubobjectParams','SubobjectDataSubsystem','SubobjectDataBlueprintFunctionLibrary',
         'BlueprintFactory','BlueprintEditorLibrary','EditorLevelLibrary.new_level']
lines=[]
for name in names:
    try:
        obj=getattr(unreal,name)
        lines.append(name+'\n'+str(obj.__doc__))
    except Exception as exc: lines.append(name+': '+str(exc))
try:
    p=unreal.AddNewSubobjectParams()
    lines.append('AddNewSubobjectParams properties: '+str([x for x in dir(p) if not x.startswith('_')]))
except Exception as exc: lines.append(str(exc))
try:
    s=unreal.get_engine_subsystem(unreal.SubobjectDataSubsystem)
    lines.append('subsystem: '+str(s))
except Exception as exc: lines.append(str(exc))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallBlueprintProbe.txt').write_text('\n\n'.join(lines),encoding='utf-8')
