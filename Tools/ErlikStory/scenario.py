"""Testlerin ortak baslangici: 50. olumu gerceklestirir."""
from pie import *

GM_DEFAULT = default_object('Core/GameMode/BP_StandGameMode')


def enemies():
    return [a for a in actors('BP_Enemy') if 'Spawner' not in a['refPath']]


def player():
    return {'refPath': actors('BP_Telekinezi_C_1')[0]['refPath']}


def reach_fifty(fall=False):
    """Oyuncuyu arenaya koyar ve 50. dusmani oldurur; fall=True ise bosluga dusurerek."""
    put(GM_DEFAULT, kills=49)
    try:
        start(26000, 0, 2100)
    finally:
        put(GM_DEFAULT, kills=0)
    wait(lambda: get(actors('BP_CutsceneDirector_C')[0], 'bEnded')['bEnded'], 20)
    gm = actors('BP_StandGameMode_C')[0]

    def in_arena():
        move(player(), 26000, 0, 2100)      # giris sahnesi oyuncuyu geri alabiliyor
        time.sleep(0.4)
        return get(gm, 'bMatchStarted')['bMatchStarted'] and location(player())[0] > 20000

    assert wait(in_arena, 12), 'mac baslamadi'
    assert wait(lambda: len(enemies()) >= 2, 8), 'dusman dogmadi'
    # havadayken olen 50. dusmanin totemi oyuncunun tam altina duser ve hemen alinir
    assert wait(lambda: location(player())[2] < 1650, 5, 0.1), 'oyuncu yere inmedi'
    if fall:
        move_together(enemies()[:2], [(26000, 0, -3400), (26300, 0, -3400)])
    assert wait(lambda: get(story(), 'stage')['stage'] >= 1, 8), 'totem asamasi baslamadi'


def story():
    return actors('BP_ErlikStory_C')[0]


def run(main):
    code = 0
    try:
        main()
        print('PASS')
    except AssertionError as error:
        print('FAIL', error)
        code = 1
    finally:
        stop()
    sys.exit(code)
