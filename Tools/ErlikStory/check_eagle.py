"""Totemden sonra kartal gelir, duraklarda oyuncuyu bekler ve heykele goturur."""
from scenario import *


def eagle():
    return actors('BP_ErlikEagle_C')


def perch():
    return get(eagle()[0], 'currentPerch')['currentPerch']


def far(a, b):
    return sum((p - q) ** 2 for p, q in zip(a, b)) ** 0.5


def main():
    reach_fifty(fall=True)
    assert wait(lambda: actors('BP_ErlikTotem_C'), 4), 'totem yok'
    assert not eagle(), 'kartal totemden once geldi'
    x, y, z = location(actors('BP_ErlikTotem_C')[0])
    move(player(), x, y, z + 60)
    assert wait(lambda: len(eagle()) == 1, 4), 'kartal gelmedi'
    bird = eagle()[0]
    points = [location(p) for p in get(bird, 'perches')['perches']]
    assert len(points) >= 5, 'durak sayisi %d' % len(points)

    def arrived(index):
        return wait(lambda: perch() == index and far(location(bird), points[index]) < 60, 16)

    assert arrived(0), 'ilk duraga konmadi: %s' % perch()
    px, py, pz = points[0]
    move(player(), px - 900, py, pz + 100)          # 600'den uzak: beklemeli
    time.sleep(3)
    assert perch() == 0, 'oyuncuyu beklemedi'
    move(player(), px - 300, py, pz + 100)
    assert arrived(1), 'yaklasinca ilerlemedi: %s' % perch()
    move(player(), *[c + d for c, d in zip(points[4], (0, 0, 120))])   # ileri atlama
    assert wait(lambda: perch() >= 5 or perch() == len(points) - 1, 6), 'ileri duraga gecmedi: %s' % perch()
    move(player(), *[c + d for c, d in zip(points[-1], (0, 0, 120))])
    assert arrived(len(points) - 1), 'son duraga gitmedi: %s' % perch()
    time.sleep(2)
    assert perch() == len(points) - 1, 'son durakta kalmadi'


run(main)
