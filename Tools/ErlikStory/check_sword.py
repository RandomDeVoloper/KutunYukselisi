"""Totem alininca ucan kilic oyuncunun yanina gelir; uzaklasinca yeniden gelir."""
from scenario import *


def distance():
    """Oyuncu ile en yakin kilic arasi."""
    px, py, pz = location(player())
    return min(((x - px) ** 2 + (y - py) ** 2 + (z - pz) ** 2) ** 0.5
               for x, y, z in map(location, actors('BP_SwordMount_C')))


def main():
    reach_fifty(fall=True)
    assert wait(lambda: actors('BP_ErlikTotem_C'), 4), 'totem yok'
    time.sleep(2)
    assert distance() > 3000, 'kilic totemden once geldi'
    x, y, z = location(actors('BP_ErlikTotem_C')[0])
    move(player(), x, y, z + 60)
    assert wait(lambda: get(story(), 'stage')['stage'] == 2, 4), 'totem alinmadi'
    assert wait(lambda: distance() < 400, 8), 'kilic gelmedi: %d' % distance()
    time.sleep(1.5)
    print('kilic uzakligi', round(distance()))
    assert 100 < distance() < 400, 'kilic binis menzilinde durmuyor'
    move(player(), 28500, 9200, location(player())[2] + 300)
    assert wait(lambda: distance() < 400, 8), 'uzaklasinca gelmedi: %d' % distance()
    print('ikinci gelis', round(distance()))


run(main)
