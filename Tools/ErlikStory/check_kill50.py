"""50. dusman totem asamasini baslatir; Oba_L, L_Trailer ve TIME'S UP acilmaz."""
from pie import *


GM_DEFAULT = default_object('Core/GameMode/BP_StandGameMode')


def main():
    put(GM_DEFAULT, kills=49)
    try:
        start(26000, 0, 2100)
    finally:
        put(GM_DEFAULT, kills=0)
    wait(lambda: get(actors('BP_CutsceneDirector_C')[0], 'bEnded')['bEnded'], 20)
    player = {'refPath': actors('BP_Telekinezi_C_1')[0]['refPath']}
    move(player, 26000, 0, 2100)
    gm = actors('BP_StandGameMode_C')[0]
    assert wait(lambda: get(gm, 'bMatchStarted')['bMatchStarted'], 6), 'mac baslamadi'
    enemies = lambda: [a for a in actors('BP_Enemy') if 'Spawner' not in a['refPath']]
    assert wait(lambda: len(enemies()) >= 2, 8), 'dusman dogmadi'
    move_together(enemies()[:2], [(26000, 0, -3400), (26300, 0, -3400)])
    time.sleep(8)
    here = world()
    assert 'Stand_Arena1' in here, 'baska harita acildi: ' + here
    story = actors('BP_ErlikStory')
    assert story, 'BP_ErlikStory yok'
    assert get(story[0], 'stage')['stage'] == 1, 'Stage 1 degil'
    gm = actors('BP_StandGameMode_C')[0]
    state = get(gm, 'kills', 'bMatchOver')
    assert state == {'kills': 50, 'bMatchOver': True}, state
    assert not enemies(), 'dusman kaldi: %d' % len(enemies())
    print('PASS')


try:
    main()
except AssertionError as error:
    print('FAIL', error)
    sys.exitcode = 1
finally:
    stop()
sys.exit(getattr(sys, 'exitcode', 0))
