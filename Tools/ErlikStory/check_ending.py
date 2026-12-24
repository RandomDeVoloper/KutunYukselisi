"""Son gece atlaninca TOYGARD yazisi bir kez cikar, sonra "devam edecek" yazisi, sonra ana menu.

L_ToyNight acikken calistirilir. Tus basili tutma betikle verilemedigi icin bSkipRequested yazilir.
`tam` ile calistirilirsa atlamadan 50 saniyenin sonunu bekler.
"""
from pie import *
from scenario import run

NIGHT = '/Game/Kutun/Maps/L_ToyNight'


def director():
    return actors('BP_ToyNight_C')[0]


def ending():
    return get(director(), 'bEnding')['bEnding']


def opacity(name):
    """Bitis ekranindaki bir parcanin gorunurlugu (0-1)."""
    part = get(get(director(), 'titleScreen')['titleScreen'], name)[name]
    return get(part, 'renderOpacity')['renderOpacity']


def main():
    full = 'tam' in sys.argv
    assert not running(), 'PIE zaten acik'
    assert value(call(SC, 'get_current_level')) == NIGHT, 'editorde L_ToyNight acik degil'
    call(ED, 'StartPIE', {'options': {'bSimulate': False, 'playMode': 'PlayMode_InViewPort',
                                      'warmupSeconds': 0, 'startTransform': xform(0, 0, 200)}})
    began = time.time()
    time.sleep(4)
    assert not ending(), 'kendiliginden bitti'
    if full:
        assert wait(ending, 52, 0.3), 'sekans bitmedi'
        assert time.time() - began > 47, 'erken bitti: %.1f' % (time.time() - began)
    else:
        put(director(), bSkipRequested=True)
        assert wait(ending, 2, 0.1), 'atlanmadi'
    time.sleep(3)
    assert 'L_ToyNight' in world(), 'yazi gorunmeden menu acildi'
    assert get(director(), 'titleCount')['titleCount'] == 1, 'yazi sayisi bir degil'
    assert wait(lambda: opacity('continued') > 0.9, 8, 0.2), 'devam edecek yazisi gorunmedi'
    assert opacity('logo') < 0.05, 'logo yazinin altinda kaldi'
    assert wait(lambda: 'L_MainMenu' in world(), 8), 'menu acilmadi: %s' % world()


run(main)
