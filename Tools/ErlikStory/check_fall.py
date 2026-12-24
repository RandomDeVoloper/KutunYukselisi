"""Totemden sonra bosluga dusen oyuncu olmez, kartalin gectigi son duraga doner.

`once` ile calistirilirsa totemden onceki dusmenin hala oldurdugunu denetler.
"""
from scenario import *

PIT = (26000, 0, -3400)


def health():
    comps = value(call(AC, 'get_components', {'actor': player()}))
    comp = [c for c in comps if c['refPath'].endswith('.Health')][0]
    return get(comp, 'bIsDead', 'currentHealth', 'maxHealth')


def far(a, b):
    return sum((p - q) ** 2 for p, q in zip(a, b)) ** 0.5


def alive():
    now = health()
    return not now['bIsDead'] and now['currentHealth'] == now['maxHealth']


def main():
    if 'once' in sys.argv:
        start(26000, 0, 2100)
        wait(lambda: get(actors('BP_CutsceneDirector_C')[0], 'bEnded')['bEnded'], 20)
        time.sleep(1)
        assert alive(), 'testten once olmus'

        def fell():
            if health()['bIsDead']:
                return True
            move(player(), 26000, 0, 2100)      # giris sahnesi geri alabildigi icin tekrar denenir
            move(player(), *PIT)
            time.sleep(0.4)
            return health()['bIsDead']

        assert wait(fell, 8), 'totemden once dusmek oldurmedi'
        return
    reach_fifty(fall=True)
    assert wait(lambda: actors('BP_ErlikTotem_C'), 4), 'totem yok'
    totem = location(actors('BP_ErlikTotem_C')[0])
    move(player(), totem[0], totem[1], totem[2] + 60)
    assert wait(lambda: get(story(), 'stage')['stage'] == 2, 4), 'totem alinmadi'
    time.sleep(1)
    move(player(), *PIT)                                    # kartal yola cikmadan
    assert wait(lambda: far(location(player()), totem) < 500, 4, 0.2), 'toteme donmedi: %s' % (location(player()),)
    assert alive(), 'can: %s' % health()

    points = [location(p) for p in get(story(), 'perches')['perches']]
    bird = lambda: get(actors('BP_ErlikEagle_C')[0], 'currentPerch', 'bGuiding')
    assert wait(lambda: bird()['bGuiding'], 10), 'kartal yola cikmadi'
    move(player(), points[3][0], points[3][1], points[3][2] + 60)
    assert wait(lambda: bird()['currentPerch'] == 4, 5), 'durak ilerlemedi: %s' % bird()
    for _ in range(2):                                      # ust uste dusme
        move(player(), *PIT)
        assert wait(lambda: far(location(player()), points[3]) < 400, 4, 0.2), 'son duraga donmedi: %s' % (location(player()),)
        time.sleep(1.5)
    assert far(location(player()), points[3]) < 400, 'durakta kalmadi: %s' % (location(player()),)
    assert alive(), 'can: %s' % health()
    assert get(story(), 'stage')['stage'] == 2 and bird()['currentPerch'] == 4
    assert get(actors('BP_StandGameMode_C')[0], 'kills')['kills'] == 50


run(main)
