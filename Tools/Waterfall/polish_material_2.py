import unreal
from pathlib import Path

root='/Game/VFX/Waterfall/Materials/'
lines=[]
def n(mat,kind,x,y,**props):
    e=unreal.MaterialEditingLibrary.create_material_expression(mat,getattr(unreal,'MaterialExpression'+kind),x,y)
    for k,v in props.items(): e.set_editor_property(k,v)
    return e
def l(a,b,pin='',out=''):
    ok=unreal.MaterialEditingLibrary.connect_material_expressions(a,out,b,pin)
    lines.append(a.get_name()+' -> '+b.get_name()+'.'+pin+' '+str(ok))

water=unreal.EditorAssetLibrary.load_asset(root+'M_Waterfall')
e={x.get_name():x for x in unreal.MaterialEditingLibrary.get_material_expressions(water)}
noise=e['MaterialExpressionMultiply_2']
flow_mix=e['MaterialExpressionMultiply_3']
offset=n(water,'Add',-80,-130)
l(noise,offset,'A')
l(n(water,'Constant',-300,-170,r=.55),offset,'B')
l(offset,flow_mix,'B')
e['MaterialExpressionConstant_6'].set_editor_property('r',.55)
e['MaterialExpressionConstant_7'].set_editor_property('r',2.8)
lines.append('water errors '+str(unreal.MaterialEditingLibrary.recompile_material(water)))
unreal.EditorAssetLibrary.save_loaded_asset(water)

pool=unreal.EditorAssetLibrary.load_asset(root+'M_Waterfall_Pool')
e={x.get_name():x for x in unreal.MaterialEditingLibrary.get_material_expressions(pool)}
foam=e['MaterialExpressionTextureSample_1']
phase=e['MaterialExpressionSubtract_1']
sine=e['MaterialExpressionSine_0']
warping=n(pool,'Multiply',20,1000)
l(foam,warping,'A','R')
l(n(pool,'Constant',-200,1150,r=5.0),warping,'B')
perturbed=n(pool,'Add',240,900)
l(phase,perturbed,'A')
l(warping,perturbed,'B')
l(perturbed,sine)
lines.append('pool errors '+str(unreal.MaterialEditingLibrary.recompile_material(pool)))
unreal.EditorAssetLibrary.save_loaded_asset(pool)
Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallPolish2Log.txt').write_text('\n'.join(lines),encoding='utf-8')
