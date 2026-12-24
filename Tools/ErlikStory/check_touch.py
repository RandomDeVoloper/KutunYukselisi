"""Heykele dokununca son gece haritasi acilir; uzaktan ya da istemeden acilmaz.

Tus basisi betikle verilemedigi icin E'nin yazdigi bTouchRequested dogrudan degistirilir.
"""
from scenario import *


def prop(name):
    return get(story(), name)[name]


def prompt():
    return get(get(prop('screen'), 'promptText')['promptText'], 'text')['text']


def main():
    reach_fifty(fall=True)
    assert wait(lambda: actors('BP_ErlikTotem_C'), 4), 'totem yok'
    x, y, z = location(actors('BP_ErlikTotem_C')[0])
    move(player(), x, y, z + 60)
    assert wait(lambda: prop('stage') == 2, 5), 'totem alinmadi'
    stone = location(prop('perches')[-1])
    assert wait(lambda: 'bTouchRequested' in json.dumps(get(story(), 'bTouchRequested')), 2), 'dokunma yok'

    time.sleep(5)                                       # kartal konusmasi bitsin, denetim baslasin
    put(story(), bTouchRequested=True)                  # uzakta E
    time.sleep(1)
    assert prop('stage') == 2 and not prompt(), 'uzaktan dokunuldu ya da istem gorundu'
    assert not prop('bTouchRequested'), 'uzaktaki basis sonraya kaldi'

    move(player(), stone[0], stone[1], stone[2] + 120)
    assert wait(lambda: 'touch the stone' in prompt(), 4), 'istem cikmadi: %r' % prompt()
    time.sleep(1)
    assert prop('stage') == 2, 'basmadan gecti'
    put(story(), bTouchRequested=True)
    assert wait(lambda: 'L_ToyNight' in world(), 12), 'son gece acilmadi: %s' % world()
    assert actors('BP_ToyNight_C') and not actors('BP_CutsceneDirector_C'), 'yanlis icerik'


run(main)
