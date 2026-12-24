# Telekinezi aç/kapa, stamina ve Space ile sahne geçme — devir notu

Tarih: 2026-12-24

Kullanıcı hedefi: (1) sinematiğin yanlışlıkla geçilmesini önlemek, (2) telekineziyi
sol tık basılı tutmak yerine aç/kapa yapmak, (3) sınırsız telekineziyi bir stamina
sistemine bağlamak. Ek olarak oturum içinde öğretici metinleri yeni kontrol
şemasına uyarlandı ve başarı parıltısı yeşile çevrildi.

**Hiçbiri PIE/Standalone'da oynanarak doğrulanmadı.** Aşağıdaki "Doğrulama"
satırları yalnızca derleme ve grafik okuma seviyesindedir; `production/qa/evidence/`
altında ekran görüntüsü kanıtı yok.

## 1. Space basılı tutarak sahne geçme

Asset: `/Game/Kutun/Cinematics/CaveOpening/BP_CutsceneDirector`,
`/Game/Kutun/UI/Widgets/WBP_Skip`.

Eski davranış: `SpaceBar.Released → Branch(bSkip) → SetbSkippedByUser → EndCutscene`
— tek dokunuş sahneyi geçiyordu. Bu zincir **silindi**.

| Yeni parça | Ne yapıyor |
|---|---|
| `bSpaceHeld` | `SpaceBar.Pressed/Released` true/false yazıyor |
| `UpdateSkipHold()` | Her kare kendini `SetTimerforNextTickbyFunctionName` ile yeniden kuruyor; `bSpaceHeld && bSkip` iken `SkipHoldTime += DeltaSeconds`, değilse 0'a dönüyor |
| `SkipHoldDuration` | 1.0 sn; dolunca `SetbSkippedByUser(true)` + `EndCutscene` |
| `SkipWidgetRef` | `ShowSkipPrompt` içinde oluşturulan WBP_Skip örneğini tutuyor |

Döngü `bEnded` ile kendini durduruyor (`EndCutscene` içindeki `SetbEnded true`).

`WBP_Skip` tarafında dolum göstergesi: Space ikonunun çevresini saat yönünde
dolaşan dört `ProgressBar` (`Bar_HoldTop/Right/Bottom/Left`), 148 × 52 px,
kalınlık 3 px, ZOrder -1 (Space görselinin altında). Dolmamış kısım koyu bakır
`0.27, 0.15, 0.085` %55; dolan kısım altın `0.823, 0.701, 0.479`.
`SetHoldProgress(Progress)` payları **kenar uzunluğuna göre** dağıtıyor
(üst 0→0.3697, sağ →0.5, alt →0.8697, sol →1.0), böylece köşe hızı sabit kalıyor.

Ölçü uyarısı: `T_UI_Space` dokusunun sınırları 329 × 172 px ama görünen tuş onun
yaklaşık %41 × %23'ü kadar ve sol-alt tarafına oturuyor. Çerçeve koordinatları
kullanıcının ekran görüntüsünden **tahmin edilerek** konuldu; oyunda kayma
görülürse dört şeridin slot `left`/`top` değerleri kaydırılmalı.

Doğrulama: her iki Blueprint derlendi, `SetHoldProgress` ve `UpdateSkipHold`
`read_graph_dsl` ile tekrar okunarak doğrulandı, ölü düğüm adası temizlendi
(fonksiyon 56 düğüm). Oynanış testi yapılmadı.

**`L_Trailer` değişmedi** — orada `BP_Telekinezi`'nin `IA_Jump.Triggered → EndCinematic`
yolu hâlâ tek dokunuşla sahneyi geçiyor.

## 2. Telekinezi aç/kapa

Asset: `/Game/Kutun/Characters/Player/BP_Telekinezi`.

`IA_Telekinesis`'in `Canceled` (idx 3) ve `Completed` (idx 4) bağlantıları koptu;
yalnız `Started` kaldı. Yeni akış:

```
IA_Telekinesis.Started → Branch(bIsGrabbing)
    true  → VariableSet_13 (mevcut bırakma zinciri)
    false → CanStartTelekinesis() → Branch(CanStart)
                true → CallFunction_61 (mevcut yakalama zinciri)
```

Ayrı bir toggle bool'u **bilerek eklenmedi**: `bIsGrabbing` otorite kabul edildi,
böylece ezme, TAB sabitleme, menzil kopması, ölüm ve stamina bitişi kaynaklı zorla
bırakmalar toggle durumunu kendiliğinden senkron tutuyor.

## 3. Stamina

Aynı asset. Yeni değişkenler ve CDO varsayılanları:

| Değişken | Değer |
|---|---|
| `Stamina` / `StaminaMax` | 100 / 100 |
| `StaminaDrainPerSec` | 12 (≈8 sn tutma) |
| `StaminaGrabCost` | 5 |
| `StaminaRegenPerSec` | 20 |
| `StaminaRegenDelay` | 1.0 |
| `StaminaMintoGrab` | 15 |

Fonksiyonlar:

- `UpdateStamina(DeltaSeconds) → ShouldRelease` — tutarken tüketir ve regen
  sayacını `StaminaRegenDelay`'e sabitler; tutmuyorken sayacı azaltır, sıfırlanınca
  `StaminaMax`'a kadar doldurur. 0'a inince `true` döner.
- `CanStartTelekinesis() → CanStart` — `Stamina >= StaminaMintoGrab` ise
  `StaminaGrabCost` düşer ve `true` döner.
- `GetStaminaPercent() → Percent` — HUD için `Stamina / StaminaMax`.

### Sürücü döngü tuzağı (önemli)

`BP_Telekinezi`'nin **`EventTick` düğümü bağlı değildir.** Kare başı iş,
`BeginPlay → Delay 5.0 → SetTimerbyEvent(Custom|TELEKINEZI, bLooping)` döngüsünden
gelir; aralık `Time` değişkenidir ve **0.08 sn**'dir (12.5 Hz). Aynı `Time`
değişkeni `UpdateObjectScale`, `UpdateCrush` ve artık `UpdateStamina`'ya
DeltaSeconds olarak verilir. Tek kapı `Branch(bIsCinematicActive)`'tir; sinematik
sırasında zincir durur.

`UpdateStamina` bu zincire `UpdateTargetHud`'dan sonra eklenen bir `Sequence` ile
takıldı: `Then0` eski zinciri (`UpdateObjectScale → UpdateCrush`) sürdürür,
`Then1` → `UpdateStamina` → `Branch(ShouldRelease)` → true → `VariableSet_13`
(zorla bırakma). Sequence kullanıldı ki zorla bırakma o karede ölçek/ezme
güncellemesini atlamasın.

Yeni kare başı mantık buraya eklenmelidir, `EventTick`'e değil.

### HUD

`/Game/Kutun/UI/Widgets/WBP_HealthBar` içine `PB_Stamina` eklendi: can barının
17 px altında, 280 × 9 px, soğuk mavi `0.3, 0.52, 0.68`, arka plan koyu
`0.008, 0.008, 0.009`, bakır kenarlık.

`UpdateStaminaBar()` fonksiyonu widget'ın mevcut `EventTick` zincirine
`UpdateDamageTrail`'den sonra eklendi. `HealthComp`'un sahibi oyuncu pawn'ı
değilse çubuk `Collapsed` oluyor — `WBP_HealthBar` `UC_HealthComponent` tarafından
düşmanlar için de oluşturulduğundan bu kapı gerekli.

## 4. Öğretici metinleri yeni kontrol şemasına uyarlandı

`Stand_Arena1` içindeki beş `BP_TutorialTrigger` örneğinin `PromptText` değeri
"hold the left mouse button" yerine "click the left mouse button" diyor.
`BP_TutorialTrigger_C_0`'a "Click again to release." cümlesi eklendi.

| Widget | Eski | Yeni |
|---|---|---|
| `WBP_TutorialControls.Lbl_Grab` | Hold to grab | Click to grab |
| `WBP_TutorialControls.Lbl_Release` | Release to let go | Click again to drop |
| `WBP_Controller.Key2Row0` | Hold LMB | Click LMB |
| `WBP_Controller.Key2Row1` | Release LMB | Click LMB again |

## 5. Başarı parıltısı yeşil

`/Game/Kutun/UI/Widgets/WBP_TutorialPrompt` → `Img_Glow` tint'i altın
`1, 0.831, 0.451` yerine yeşil **`0.45, 1.0, 0.55`**. `UpdateFx` bu parıltıyı
`DoneTime >= 0` iken 0.6, adım ilerleyince 0.3 opaklıkla yakıyor; yani ara adımlar
da sönük yeşil parlıyor.

Bilerek değiştirilmeyenler:
- `Img_Frame` bakır kaldı (`0.645, 0.451, 0.195`) — kullanıcı çerçeveyi istemedi.
- `SetTitleGlow` tek fonksiyonda hem prompt açılışını hem tamamlanmayı aynı altına
  lerp ediyor; yeşile çevirmek açılışı da yeşil yapardı. Ayırmak için fonksiyonun
  ikiye bölünmesi gerekir.
- `Img_Check` (`T_UI_HudEmblem`) beyaz tint ile çiziliyor, yani dokunun kendi rengi
  görünüyor. Yeşil tint dokunun rengiyle çarpılacağı için sonuç görülmeden
  değiştirilmedi.

## 6. Açık kalanlar

1. **PIE/Standalone doğrulaması ve ekran görüntüsü kanıtı yok.** Test adımları:
   sinematikte 5. saniyeden sonra Space'e dokunmak geçmemeli, ~1 sn basılı tutmak
   çerçeveyi doldurup geçmeli; tek tık tut / tekrar tık bırak; bir nesneyi ~8 sn
   tutunca zorla bırakma, ~1 sn sonra dolum; stamina çubuğu oyuncu HUD'unda
   görünmeli, düşman barlarında görünmemeli. Sinematik ~51 sn, SKIP uyarısı 5.
   saniyede çıkıyor. **Escape PIE'yi kapattığı için Standalone kullanılmalı.**
2. **Stamina tasarımı yeniden tartışılıyor.** Kullanıcının niyeti kaynak yönetimi
   değil, "gücümüz henüz tam değil" algısı; süreyi uzatmak istiyor ve oyuncunun
   taktiksel baskı hissetmesini istemiyor. Açık soru: sıfıra inmek normal oynanışta
   olmalı mı, yoksa yalnız uzun süre inatla tutunca görülen bir uç durum mu?
3. **Balta elde çarpışma şikâyeti çözülmedi.** `BP_Axe.SetAxeCollision(0)` zaten
   `QueryOnly` + tüm kanallar `Ignore` + `Pawn` `Overlap` + `Visibility`/`Camera`
   `Ignore` yapıyor ve `Equip` bunu mod 0 ile çağırıyor; ebeveyn `BP_Throwable`'ın
   event grafiğinde collision'a dokunan düğüm yok. Yani ya `Equip` o anda hiç
   çalışmıyor ya da çarpan şey balta değil. Ölçüm reçetesi: Standalone'da balta
   eldeyken takılma noktasında durup canlı `StaticMeshComponent`'in
   `CollisionEnabled` ve kanal yanıtları okunmalı.
   Uyarı: `read_graph_dsl` birleşen exec akışını yanlış gösteriyor — mod 0'ın dalı
   tek satır gibi görünüyor ama gerçekte ortak kuyrukla birleşiyor. Bu fonksiyonda
   `get_node_infos` kullanılmalı.
4. **`BP_TutorialTrigger_C_4`'ün metni `"Tele"`** — yarım kalmış yer tutucu,
   `Duration 35` ile oyuncuya gösteriliyor.
5. **`WBP_Controller`'da "Click LMB → Throw after release" satırı** eski basılı-tut
   modelinden kalma; fırlatma sağ tık ve o yolda zaten açık bir bug var, bu yüzden
   dokunulmadı.

## Bu commit'e dahil edilmeyen çalışma ağacı değişiklikleri

`Config/DefaultEngine.ini`, `BP_Enemy`, `SM_Cave_Suspension_Bridge`, `WBP_Options`,
`BP_Axe` ve `Megaplant_Library/Tree_Yoshino_Cherry/*` bu oturumda değiştirilmedi;
önceden var olan değişikliklerdir ve commit'e alınmadı.

`Stand_Arena1.umap` **hem** bu oturumun prompt metinlerini **hem de** önceden var
olan seviye değişikliklerini taşıyor; ikili asset olduğu için ayrıştırılamadı.
