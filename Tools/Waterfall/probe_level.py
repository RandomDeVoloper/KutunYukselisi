import unreal
from pathlib import Path
lines=[]
for klass,name in [(unreal.LevelEditorSubsystem,'new_level'),(unreal.LevelEditorSubsystem,'save_current_level'),(unreal.LevelEditorSubsystem,'load_level'),(unreal.EditorAssetLibrary,'duplicate_asset')]:
    try: lines.append(str(klass.__name__)+'.'+name+'\n'+str(getattr(klass,name).__doc__))
    except Exception as e: lines.append(str(e))
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallLevelProbe.txt').write_text('\n'.join(lines),encoding='utf-8')
