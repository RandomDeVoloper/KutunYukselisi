import json
def find():
    return execute_tool('editor_toolset.toolsets.scene.SceneTools.find_actors',json.dumps({'name':'','tag':'','collision_channels':[]}))['returnValue']
def label(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_label',json.dumps({'actor':a}))['returnValue']
def transform(a):
    return execute_tool('editor_toolset.toolsets.actor.ActorTools.get_actor_transform',json.dumps({'actor':a}))['returnValue']
def run():
    return {'actors':[{'actor':a,'label':label(a),'transform':transform(a)} for a in find()]}
