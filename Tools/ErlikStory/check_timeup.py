"""50'den once sure biterse eski TIME'S UP akisi calisir, Erlik akisi baslamaz."""
from pie import *

GM_DEFAULT = default_object('Core/GameMode/BP_StandGameMode')


def main():
    before = get(GM_DEFAULT, 'matchDuration')['matchDuration']
    put(GM_DEFAULT, matchDuration=4)
    try:
        start(26000, 0, 2100)
    finally:
        put(GM_DEFAULT, matchDuration=before)
    wait(lambda: get(actors('BP_CutsceneDirector_C')[0], 'bEnded')['bEnded'], 20)
    player = {'refPath': actors('BP_Telekinezi_C_1')[0]['refPath']}
    move(player, 26000, 0, 2100)
    gm = actors('BP_StandGameMode_C')[0]
    assert wait(lambda: get(gm, 'bMatchOver')['bMatchOver'], 15, 0.2), 'sure bitince mac bitmedi'
    assert get(actors('BP_ErlikStory')[0], 'stage')['stage'] == 0, 'Erlik akisi yanlislikla basladi'
    assert 'Stand_Arena1' in world()
    print('PASS')


try:
    main()
except AssertionError as error:
    print('FAIL', error)
    sys.exitcode = 1
finally:
    stop()
sys.exit(getattr(sys, 'exitcode', 0))
