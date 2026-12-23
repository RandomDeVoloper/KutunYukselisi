"""Erlik dogrulamalari icin ortak PIE yardimcilari. Editor acik olmali."""
import sys
import time

from mcp import call, json, text, value

ED = 'EditorToolset.EditorAppToolset'
SC = 'editor_toolset.toolsets.scene.SceneTools'
AC = 'editor_toolset.toolsets.actor.ActorTools'
OB = 'editor_toolset.toolsets.object.ObjectTools'
MAP = '/Game/Kutun/Maps/Stand_Arena1'
ONE = {'x': 1, 'y': 1, 'z': 1}


def running():
    return value(call(ED, 'IsPIERunning'))


def start(x, y, z, yaw=0):
    if running():
        sys.exit('DUR: PIE zaten acik, baskasi kullaniyor olabilir')
    if value(call(SC, 'get_current_level')) != MAP:
        sys.exit('DUR: editorde Stand_Arena1 acik degil')
    director = actors('BP_CutsceneDirector_C')[0]
    seconds = get(director, 'cutsceneDuration')['cutsceneDuration']
    put(director, cutsceneDuration=2)       # giris sahnesini yalnizca bu PIE icin kisalt
    try:
        call(ED, 'StartPIE', {'options': {
            'bSimulate': False, 'playMode': 'PlayMode_InViewPort', 'warmupSeconds': 1,
            'startTransform': xform(x, y, z, yaw)}})
    finally:
        put(director, cutsceneDuration=seconds)


def stop():
    if running():
        call(ED, 'StopPIE')


def xform(x, y, z, yaw=0):
    return {'location': {'x': x, 'y': y, 'z': z},
            'rotation': {'pitch': 0, 'yaw': yaw, 'roll': 0}, 'scale': ONE}


def actors(name):
    """Adinda `name` gecen PIE aktorleri."""
    found = value(call(SC, 'find_actors', {'name': '', 'tag': '', 'collision_channels': []})) or []
    return [a for a in found if name in a['refPath'].rsplit('.', 1)[-1]]


def world():
    found = value(call(SC, 'find_actors', {'name': '', 'tag': '', 'collision_channels': []})) or []
    return found[0]['refPath'].split(':')[0].rsplit('/', 1)[-1] if found else ''


def get(ref, *props):
    raw = value(call(OB, 'get_properties', {'instance': ref, 'properties': list(props)}))
    return json.loads(raw)


def put(ref, **props):
    return value(call(OB, 'set_properties', {'instance': ref, 'values': json.dumps(props)}))


def location(ref):
    p = value(call(AC, 'get_actor_transform', {'actor': ref}))['location']
    return p['x'], p['y'], p['z']


def move(ref, x, y, z, yaw=0):
    return value(call(AC, 'set_actor_transform', {'actor': ref, 'xform': xform(x, y, z, yaw)}))


def wait(cond, seconds, step=0.5):
    end = time.time() + seconds
    while time.time() < end:
        try:
            if cond():
                return True
        except Exception:
            pass
        time.sleep(step)
    return False


def default_object(asset):
    """Blueprint'in varsayilan nesnesi (CDO); asset ornegi: Core/GameMode/BP_StandGameMode."""
    name = asset.rsplit('/', 1)[-1]
    return value(call('editor_toolset.toolsets.blueprint.BlueprintTools', 'get_default_object',
                      {'blueprint': {'refPath': '/Game/Kutun/%s.%s' % (asset, name)}}))


def move_together(refs, places):
    """Aktorleri ayni karede tasir; ayni andaki olumleri denemek icin."""
    items = [{'actor': r, 'xform': xform(*p)} for r, p in zip(refs, places)]
    script = ("import json\ndef run():\n"
              "    for i in json.loads(%r):\n"
              "        execute_tool('%s.set_actor_transform', json.dumps(i))\n"
              "    return {'ok': True}\n") % (json.dumps(items), AC)
    return text(call('editor_toolset.toolsets.programmatic.ProgrammaticToolset',
                     'execute_tool_script', {'script': script}))


def screenshot(path, x, y, z, pitch, yaw):
    """Editor sahnesinin goruntusunu alir; PIE aktorleri gorunmez."""
    import base64
    notes = {'gridSpacing': 0, 'gridExtent': 0, 'gridHeight': 0,
             'maxLabelDistance': 0, 'classFilter': [], 'maxLabels': 0}
    pose = xform(x, y, z, yaw)
    pose['rotation']['pitch'] = pitch
    shot = value(call(ED, 'CaptureViewport', {'captureTransform': pose, 'annotations': notes}))
    with open(path, 'wb') as file:
        file.write(base64.b64decode(shot.get('image', shot)['data']))
