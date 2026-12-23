"""Totem bir kez, zeminin hemen ustunde belirir; ustunden gecince alinir."""
from scenario import *


def main():
    reach_fifty(fall=True)
    totems = lambda: actors('BP_ErlikTotem_C')
    assert wait(lambda: len(totems()) == 1, 4), 'totem sayisi %d' % len(totems())
    time.sleep(1)
    assert len(totems()) == 1, 'birden cok totem'
    x, y, z = location(totems()[0])
    px, py, pz = location(player())
    print('totem', round(x), round(y), round(z), 'oyuncu', round(px), round(py), round(pz))
    assert abs(z - pz) < 400, 'totem oyuncunun duzeyinde degil'
    assert abs(x - px) < 3000 and abs(y - py) < 3000, 'totem uzakta'
    assert get(story(), 'stage')['stage'] == 1
    mounts = actors('BP_SwordMount_C')
    assert mounts, 'haritada BP_SwordMount yok'
    home = location(mounts[0])
    move(mounts[0], x, y, z + 60)           # bos kilic totemi almamali
    time.sleep(1)
    assert get(story(), 'stage')['stage'] == 1, 'bos kilic totemi aldi'
    move(mounts[0], *home)
    move(player(), x, y, z + 60)
    assert wait(lambda: get(story(), 'stage')['stage'] == 2, 4), 'totem alinmadi'
    assert wait(lambda: not totems(), 3), 'totem yok olmadi'


run(main)
