# Görev tamamlandı geri bildirimi

**Neden:** Görev bitince yalnızca yazı değişiyor; oyuncu görevin tamamlandığını veya yenisinin başladığını fark etmiyor.

**Renk kararı (kullanıcı, 2026-12-23):** Yeşil değil, altın. Başlıklar ve çerçeve zaten bakır/altın
tonunda olduğundan başarı anı parlaklıkla ayrılır: parlama Kut Parlağı `#FFEBB3`, kalan çerçeve Kut Altını `#D2B37A`.

## Davranış

| An | Görünen |
|---|---|
| Adım bitti | Kısa, hafif altın parıltı (0,4 sn) + kısa davul |
| Görev bitti | Soldan sağa ışık (0,6 sn), altın çerçeve, parlak başlık, köşeye basılan rünlü mühür, davul + bronz çan sesi |
| Kapanış | 2,1. saniyede yukarı kayarak solar, 2,5. saniyede kalkar (mevcut süre) |
| Yeni görev | Kutu alttan kayarak gelir, başlık bir kez parlar |

Bekletme mekanizması gerekmedi: `CanStartLesson`, ekranda eski kutu varken yeni görevi zaten başlatmıyor.

## Kapsam dışı

Görev sırası, tamamlanma koşulları, metinler, süreler, sağdaki kontrol listesi.

## Yaklaşımlar

1. **Widget kendi `Tick`'inde canlandırır (seçilen).** `WBP_IntroCaption` da böyle çalışıyor; tüm görsel tek yerde.
2. UMG animasyonu: tasarımcıda düzenlemesi kolay, fakat MCP ile anahtar kare eklenemiyor.
3. Yalnız renk değiştirme: en ucuzu, fakat bakır arayüzde altın renk hareketsiz fark edilmez.

## Plan

1. `M_UI_TaskSweep` (ışık bandı) UI materyali, `Kutun/UI/Materials`.
2. `WBP_TutorialPrompt`: panel bir Overlay'e alınır; üstüne `Img_Glow`, `Img_Sweep`, `Img_Frame`, `Img_Check` (rünlü amblem, mühür).
   Fonksiyonlar: `PlayStep`, `PlayComplete`, `UpdateFx`, `SetSweep`, `SetTitleGlow`.
   Ayar: `FxRate`, `DoneSound`, `StepSound`.
3. `BP_TutorialTrigger`: `AdvanceTutorialStep` -> `PlayStep`; `CompleteTutorial` -> `PlayComplete`.
4. Doğrulama (PIE): tamamlanma, adım geçişi, hızlı görev geçişi, süre dolunca yeniden başlama (parlamamalı),
   log'da Blueprint hatası olmaması. Ekran görüntüleri `production/qa/evidence/`.

## Durum (2026-12-23)

1-3 yapıldı, derlendi, kaydedildi. 4 (oyunda doğrulama) henüz yapılmadı.
