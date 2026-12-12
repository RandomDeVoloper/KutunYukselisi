import unreal
from pathlib import Path
level=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
ok=level.new_level('/Game/VFX/Waterfall/L_Waterfall_Test',False)
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallLevelCreated.txt').write_text(str(ok),encoding='utf-8')
