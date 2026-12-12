import unreal
import traceback
from pathlib import Path

root='/Game/VFX/Waterfall'
log=Path(r'C:\Users\Niyazi\KutunYukselisi\Saved\WaterfallPolishLog.txt')
lines=[]
def report(v): lines.append(str(v)); log.write_text('\n'.join(lines),encoding='utf-8')
def n(mat,kind,x,y,**props):
    obj=unreal.MaterialEditingLibrary.create_material_expression(mat,getattr(unreal,'MaterialExpression'+kind),x,y)
    for k,v in props.items(): obj.set_editor_property(k,v)
    return obj
def l(a,b,pin='',out=''):
    ok=unreal.MaterialEditingLibrary.connect_material_expressions(a,out,b,pin)
    if not ok: report('link failed: '+a.get_name()+' -> '+b.get_name()+'.'+pin)
try:
    mat=unreal.EditorAssetLibrary.load_asset(root+'/Materials/M_Waterfall')
    e={x.get_name():x for x in unreal.MaterialEditingLibrary.get_material_expressions(mat)}
    uv=e['MaterialExpressionTextureCoordinate_0']
    foam=e['MaterialExpressionTextureSample_2']
    blend=e['MaterialExpressionLinearInterpolate_0']
    original=e['MaterialExpressionSaturate_0']
    v=n(mat,'ComponentMask',-1100,1450,r=False,g=True,b=False,a=False)
    l(uv,v)
    foam_r=n(mat,'ComponentMask',-1100,1650,r=True,g=False,b=False,a=False)
    l(foam,foam_r)
    variation=n(mat,'Multiply',-850,1650)
    l(foam_r,variation,'A')
    l(n(mat,'Constant',-1050,1820,r=.28),variation,'B')
    warped=n(mat,'Add',-620,1450)
    l(v,warped,'A'); l(variation,warped,'B')
    top_gain=n(mat,'Multiply',-400,1450)
    l(warped,top_gain,'A')
    l(n(mat,'Constant',-620,1780,r=4.0),top_gain,'B')
    top=n(mat,'OneMinus',-180,1450)
    l(top_gain,top)
    top_sat=n(mat,'Saturate',40,1450)
    l(top,top_sat)
    bottom=n(mat,'Subtract',-850,1980)
    l(v,bottom,'A')
    l(n(mat,'Constant',-1050,2150,r=2.03),bottom,'B')
    bottom_gain=n(mat,'Multiply',-620,1980)
    l(bottom,bottom_gain,'A')
    l(n(mat,'Constant',-850,2180,r=4.0),bottom_gain,'B')
    bottom_sat=n(mat,'Saturate',-400,1980)
    l(bottom_gain,bottom_sat)
    max_a=n(mat,'Max',250,1350)
    l(original,max_a,'A'); l(top_sat,max_a,'B')
    max_b=n(mat,'Max',480,1350)
    l(max_a,max_b,'A'); l(bottom_sat,max_b,'B')
    l(max_b,blend,'Alpha')
    report('waterfall compile: '+str(unreal.MaterialEditingLibrary.recompile_material(mat)))
    unreal.EditorAssetLibrary.save_loaded_asset(mat)

    factory=unreal.MaterialFactoryNew()
    floor=unreal.AssetToolsHelpers.get_asset_tools().create_asset('M_Waterfall_TestFloor',root+'/Materials',unreal.Material,factory)
    floor.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT)
    col=n(floor,'Constant3Vector',-100,0,constant=unreal.LinearColor(.018,.027,.031,1))
    unreal.MaterialEditingLibrary.connect_material_property(col,'',unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    report('floor compile: '+str(unreal.MaterialEditingLibrary.recompile_material(floor)))
    unreal.EditorAssetLibrary.save_loaded_asset(floor)
except Exception:
    report(traceback.format_exc())
