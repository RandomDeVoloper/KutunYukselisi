"""50. dusman totem asamasini baslatir; Oba_L, L_Trailer ve TIME'S UP acilmaz."""
from scenario import *


def main():
    reach_fifty(fall=True)              # iki dusman ayni karede olur
    time.sleep(7)
    here = world()
    assert 'Stand_Arena1' in here, 'baska harita acildi: ' + here
    stage = get(story(), 'stage')['stage']
    assert stage == 1, 'Stage 1 degil: %s, oyuncu %s, totem %s' % (
        stage, location(player()), [location(t) for t in actors('BP_ErlikTotem_C')])
    state = get(actors('BP_StandGameMode_C')[0], 'kills', 'bMatchOver')
    assert state == {'kills': 50, 'bMatchOver': True}, state
    assert not enemies(), 'dusman kaldi: %d' % len(enemies())


run(main)
