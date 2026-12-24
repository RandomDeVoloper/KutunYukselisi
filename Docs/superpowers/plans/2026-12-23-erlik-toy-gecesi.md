# Erlik ve Toy Gecesi (İlk Oynanır Parça) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 50. düşmandan ana menüye kadar totem, kartal, toy gecesinde Sabitle sınavı ve yemin takılmadan oynansın.

**Architecture:** Bütün akışı `Stand_Arena1`'e konan tek bir aktör, `BP_ErlikStory`, aşama numarasıyla yönetir; diğer parçalar ona haber verir. Toy gecesi (`Oba_L`) ayrı harita olarak açılmaz, `Stand_Arena1`'in içine uzak bir noktaya bölüm olarak yüklenir. Böylece 50 düşman silinmez, giriş sinematiği tekrar oynamaz ve `Oba_L`'de maç sayacı başlamaz.

**Tech Stack:** Unreal Engine 5.8, Blueprint, UMG, `unreal-mcp`, Python (`py`) doğrulama betikleri.

**Spec:** `design/gdd/erlik-toy-gecesi.md`

## Global Constraints

- Blueprint-only; C++ yok. `.uasset`/`.umap` yalnızca editörle ya da `unreal-mcp` ile değişir.
- Editör ana klasörü açar: `C:/Users/Niyazi/KutunYukselisi`, bugünkü dal `claude/throw-damage-on-main`. Asset işi orada yapılır. Editör açıkken dal değiştirilmez, tek editör çalışır, aynı anda tek kişi asset düzenler.
- PIE açıkken Blueprint düzenlenmez. Haritayı değiştirmeden önce `is_dirty` ile kaydedilmemiş iş kontrol edilir.
- Commit yalnızca kullanıcı bu planı ve commit adımlarını onayladıysa atılır; push yapılmaz. Yalnızca adı geçen dosyalar eklenir.
- Yeni oyuncu gücü yok. Kartalın dalışı, pusu ve diğer üç sınav bu planda yok.
- Altın renk yalnızca oyuncunun gücünde; kartal ve heykel Gök Mavisi `#3E6FA3`, ruhlar turkuaz.
- Erlik'in replikleri Türkçe; ekrandaki görev ve altyazılar İngilizce. Türkçe harf gereken yerde `ToygardText`/`ToygardHeading` fontu kullanılır.
- Ayar değerleri örnekten düzenlenebilir değişkendir: hedef 50, kartal mesafesi 600, kaya arası 4 sn, gölge 1,5 sn, basamak 3, yardım 2.
- DSL ile yazılan her grafik geri okunur, kopuk eski düğümler silinir, Blueprint editörde hatasız derlenir.

## Review Focus

- Oyuncu uçan kılıcın üstündeyken totemden geçer ya da heykele varır: totem alınmalı, dokunmak için inmesi istenmeli. (Görev 3, 6)
- Oyuncu elinde nesne tutarken toy gecesine geçer: nesne bırakılmalı, eller kilitli kalmamalı. (Görev 6)
- İki düşman aynı anda ölür ya da 50. ölüm süre bitişiyle çakışır: tek totem, TIME'S UP yok. (Görev 2)
- Oyuncu kayanın altında kalır ya da toy gecesinde boşluğa düşer: ölüm ekranı değil, yarığın başı. (Görev 5, 7)
- Oyuncu kararma ya da sınav sırasında duraklatır: her şey durur, dönünce kaldığı yerden sürer. (Görev 8)

## Dosyalar

Yollar `Content/Kutun/` altındadır.

| Dosya | İş |
|---|---|
| Yeni `Gameplay/Erlik/BP_ErlikStory` | Aşama, görev yazısı, son durak, geçişler |
| Yeni `Gameplay/Erlik/BP_ErlikTotem` | Toplanan totem |
| Yeni `Gameplay/Erlik/BP_ErlikEagle` | Duraklar arasında uçan kartal |
| Yeni `Gameplay/Erlik/BP_FallingRock` | `BP_Throwable` çocuğu, kırılan kaya |
| Yeni `Gameplay/Erlik/BP_RockTrial` | Kaya üretimi, yardım, sınavın bitişi |
| Yeni `Gameplay/Erlik/M_ErlikSpirit` | Mavi, ışıyan ruh materyali |
| Yeni `UI/Widgets/WBP_ErlikStory` | Görev, altyazı, istem, kararma, TOYGARD yazısı |
| Değişir `Core/GameMode/BP_StandGameMode` | `AddKill` artık harita açmaz |
| Değişir `UI/Widgets/WBP_StandHUD` | 50'deki `L_Trailer` geçişi kalkar |
| Değişir `Characters/Enemies/Spawners/BP_EnemySpawner` | `StopSpawning` |
| Değişir `Core/Components/UC_HealthComponent` | Totemden sonra ölüm yerine son durak |
| Değişir `Maps/Stand_Arena1`, `Maps/Oba_L`, `Config/DefaultGame.ini` | Yerleşim, paketleme |
| Yeni `Tools/ErlikStory/*.py` | MCP istemcisi ve doğrulamalar |

**Aşamalar (`Stage`, int):** 0 beklemede, 1 totem düştü, 2 kartalı izle, 3 toy gecesi, 4 yemin, 5 bitti.

---

### Task 1: Yürünebilirlik ve düşen kaya denemesi

**Files:**
- Create: `Tools/ErlikStory/mcp.py` (JSON-RPC istemcisi: `call(toolset, tool, args)`, `value(result)`)
- Create: `production/qa/evidence/erlik-task1-notlar.md`

**Interfaces:**
- Produces: heykele çıkan yolun nokta listesi (`Perch` konumları) ve oyuncunun heykel önünde durduğu nokta (`TouchPoint`); iki denemenin sonucu.

- [ ] **Step 1:** PIE'de sinematiği atla, oyuncuyu arenaya taşı (26000, 0, 2000 civarı) ve üç taş yolu heykelin platformuna kadar gerçek girişle yürü. Heykel sınırları: x 36329..46754, y 18253..28455, z 5754'ten başlar.
- [ ] **Step 2:** Takılınan yerde hangi hacmin durdurduğunu yaz. Adaylar: `BlockingVolume3` (yaw -114), `BlockingVolume4` (-33), `BlockingVolume6` (48), `BlockingVolume7` (30). Beklenen: en az bir yol baştan sona yürünür ya da onu kesen hacmin adı bilinir.
- [ ] **Step 3:** PIE'de fizik simülasyonu açık bir `BP_Throwable`'ı oyuncunun 800 birim önünde, 1500 birim yukarıdan bırak. Düşerken sol tıkla tut, TAB ile sabitle, üstüne çık. Beklenen: nesne havada kalır, oyuncuyu taşır.
- [ ] **Step 4:** Kaya yakalamak elle 5 denemede en az 3 kez başarılmazsa düşüş hızını düşür ve başaran değeri not et; Görev 7 `FallSpeed` olarak bunu kullanır.
- [ ] **Step 5:** Üç yol da kapalı ve hacim kaldırılınca dışarı düşülüyorsa **dur, kullanıcıya sor**. Aksi halde notları ve ekran görüntülerini kaydet.
- [ ] **Step 6: Commit** `chore: Erlik yolu ve düşen kaya denemesi` (iki dosya ve görüntüler).

### Task 2: 50. düşman akışı başlatır

**Files:**
- Create: `BP_ErlikStory`, `WBP_ErlikStory`, `Tools/ErlikStory/check_kill50.py`
- Modify: `BP_StandGameMode:AddKill`, `WBP_StandHUD:EventGraph`, `BP_EnemySpawner`, `Stand_Arena1`

**Interfaces:**
- Produces (`BP_ErlikStory`): `Stage: int`, `KillTarget: int = 50`, `CheckpointTransform: Transform`, `StartTotemStage(DeathLocation: Vector)`, `SetStage(NewStage: int)`, `IsStoryActive() -> bool` (Stage 1..4).
- Produces (`WBP_ErlikStory`): `SetQuest(Text)`, `ShowLine(Text, Seconds: float)`, `SetPrompt(Text)` (boş metin gizler), `FadeTo(Alpha: float, Seconds: float)`, `ShowTitle()`.
- Produces (`BP_EnemySpawner`): `StopSpawning()`.

- [ ] **Step 1: Başarısız doğrulamayı yaz.** `check_kill50.py`, PIE açıkken GameMode'un `Kills` değerini 49 yapar, iki düşmanı aynı karede `DeathZone_OutOfBounds` içine taşır ve 8 sn sonra şunları ister:

```python
assert current_level().endswith("Stand_Arena1")   # Oba_L ya da L_Trailer açılmadı
assert story["Stage"] == 1
assert count_actors("BP_Enemy_C") == 0            # kalanlar gitti, yenisi doğmadı
assert count_widgets("WBP_Result_C") == 0
assert gamemode["bMatchOver"] is True
```

- [ ] **Step 2:** Çalıştır: `py Tools/ErlikStory/check_kill50.py`. Beklenen: FAIL, çünkü bugün `Oba_L` açılıyor.
- [ ] **Step 3:** `StopSpawning()`: `RampUp`, `UpdateTension`, `SpawnOne` zamanlayıcılarını temizle, `MaxAlive` ve `MaxAliveCap`'i 0 yap. `bStarted` true kalır; arena tetikleyicisi üretimi yeniden başlatamaz.
- [ ] **Step 4:** `AddKill` 50'ye ulaşınca `OpenLevel` yerine `BP_ErlikStory.StartTotemStage` çağırsın. Haritada `BP_ErlikStory` yoksa hiçbir harita açmasın. Ölüm konumu olarak oyuncuya en yakın yeni ölen düşman, bulunamazsa sıfır vektörü geçilsin.
- [ ] **Step 5:** `StartTotemStage`: Stage 0 değilse çık. `MatchTimer`'ı temizle, `bMatchOver` true yap, `StopSpawning` çağır, yaşayan düşmanları mevcut ölüm efektiyle kaldır, `WBP_StandHUD`'u kaldır, `SetStage(1)`.
- [ ] **Step 6:** `WBP_StandHUD`'daki `Kills >= 50` dalını (yükleme ekranı, 5 sn bekleme, `L_Trailer`) sil.
- [ ] **Step 7:** `WBP_ErlikStory`'yi kur, `BP_ErlikStory` BeginPlay'de ekrana eklesin (başta her parça gizli). Aktörü `Stand_Arena1`'de `4_TanriAlani` klasörüne koy.
- [ ] **Step 8:** Betiği yeniden çalıştır. Beklenen: PASS. Ayrıca `Kills` 49 iken süreyi bitir: TIME'S UP bugünkü gibi çıkmalı.
- [ ] **Step 9: Commit** `feat: 50. düşman Erlik akışını başlatıyor`.

### Task 3: Totem

**Files:**
- Create: `BP_ErlikTotem`, `Tools/ErlikStory/check_totem.py`
- Modify: `BP_ErlikStory`

**Interfaces:**
- Consumes: `StartTotemStage`, `SetStage`.
- Produces: `BP_ErlikStory.OnTotemTaken()` (Stage 1 ise 2 yapar), `FindTotemLocation(DeathLocation: Vector) -> Vector`.

- [ ] **Step 1: Başarısız doğrulama:** Görev 2'nin durumundan sonra `BP_ErlikTotem_C` sayısı tam 1; totem ile altındaki zemin arası 200 birimden az; oyuncu üstüne taşınınca sayı 0 ve `Stage == 2`. Aynı kontrol oyuncu `BP_SwordMount` üstündeyken de geçmeli.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `FindTotemLocation`: ölüm noktasından aşağı 1000 birim iz sür; zemin yoksa ya da nokta sıfırsa oyuncunun 300 birim önünü, o da olmazsa oyuncunun altındaki zemini kullan.
- [ ] **Step 4:** `BP_ErlikTotem`: `SM_CrimsonMedallion`, yavaş dönüş, uzaktan görünen turkuaz nokta ışığı, küre tetikleyici. Oyuncu ya da onu taşıyan `BP_SwordMount` değince `OnTotemTaken`.
- [ ] **Step 5:** Çalıştır, PASS gör; ekran görüntüsünü `production/qa/evidence/erlik-totem.png` olarak sakla.
- [ ] **Step 6: Commit** `feat: totem`.

### Task 4: Kartal yol gösterir

**Files:**
- Create: `BP_ErlikEagle`, `M_ErlikSpirit`, `Tools/ErlikStory/check_eagle.py`
- Modify: `BP_ErlikStory`, `Stand_Arena1`

**Interfaces:**
- Consumes: Görev 1'in `Perch` listesi, `OnTotemTaken`, `SetQuest`, `ShowLine`.
- Produces (`BP_ErlikEagle`): `Perches: Array<TargetPoint>`, `AdvanceDistance: float = 600`, `CurrentPerch: int`, `StartGuiding()`, `FlyTo(Location: Vector)`, `OnPerchReached(Index: int)`.

- [ ] **Step 1: Başarısız doğrulama:** totem alınınca kartal sayısı 1; oyuncu durağa 700 birimdeyken 5 sn boyunca `CurrentPerch` değişmez; 550'ye gelince 1 artar; oyuncu ileri bir durağa taşınınca kartal ona en yakın duraktan sonrakine geçer; son durakta kalır.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** Kartalı motorun temel şekillerinden (gövde ve iki çırpan kanat) `M_ErlikSpirit` ile kur. Çarpışması kapalı, hasar almaz. `FlyTo` yumuşak ivmeyle ve yay çizerek gider, varınca konar ve oyuncuya döner.
- [ ] **Step 4:** `OnTotemTaken`: kartal heykelin gözlerinden çıkıp oyuncunun yanına iner, `SetQuest("Go to Erlik")`, ardından `StartGuiding`.
- [ ] **Step 5:** Görev 1'deki noktalara `TargetPoint` koy (`ErlikPerch_01..N`), sonuncusu `TouchPoint` yanında. Yolu kesen hacim varsa çarpışması yalnızca Stage 2'de kapanır. Yol zaten açıksa girişine görünmez bir engel (`ErlikPathGate`) koy ve onu Stage 2'de kapat.
- [ ] **Step 6:** Çalıştır, PASS gör. Yolu elle baştan sona izle, görüntüyü `erlik-kartal.png` olarak sakla.
- [ ] **Step 7: Commit** `feat: kartal yol gösteriyor`.

### Task 5: Totemden sonra düşmek ölüm değil

**Files:**
- Create: `Tools/ErlikStory/check_fall.py`
- Modify: `UC_HealthComponent:Die`, `BP_ErlikStory`, `BP_ErlikEagle`

**Interfaces:**
- Consumes: `IsStoryActive`, `OnPerchReached`.
- Produces: `BP_ErlikStory.SetCheckpoint(T: Transform)`, `RespawnAtCheckpoint()`.

- [ ] **Step 1: Başarısız doğrulama:** Stage 2'de oyuncu `DeathZone_OutOfBounds` içine taşınır; 3 sn sonra `WBP_Restart_C` sayısı 0, oyuncu son durağa 300 birimden yakın, canı tam, `Kills` hâlâ 50. Stage 0'da aynı hareket bugünkü `WBP_Restart`'ı gösterir.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `Die` başında: sahibi oyuncuysa ve `IsStoryActive` ise `RespawnAtCheckpoint` çağır ve çık; `bIsDead` true olmaz, `OnDeath` yayınlanmaz.
- [ ] **Step 4:** `RespawnAtCheckpoint`: 0,3 sn karart, tutulan nesneyi bırak, hızı sıfırla, `CheckpointTransform`'a taşı, canı doldur, aç. Durak kaydı oyuncu yerdeyken `OnPerchReached` ile güncellenir; ilk kayıt totemin yeridir.
- [ ] **Step 5:** Çalıştır, PASS gör. Düşman ölümlerinin değişmediğini Görev 2 betiğiyle doğrula.
- [ ] **Step 6: Commit** `feat: totemden sonra son durağa dönüş`.

### Task 6: Heykele dokunuş ve toy gecesine geçiş

**Files:**
- Create: `Tools/ErlikStory/check_transition.py`
- Modify: `BP_ErlikStory`, `Stand_Arena1`, `Oba_L`, `Config/DefaultGame.ini`

**Interfaces:**
- Consumes: `TouchPoint`, `FadeTo`, `SetPrompt`, `SetCheckpoint`.
- Produces: `TryTouchStatue()`, `EnterToyNight()`, `ReturnToStatue()`; `Oba_L` içinde `TargetPoint` etiketleri `ToyStart`, `TrialStart`, `TrialEnd`.

- [ ] **Step 1: Başarısız doğrulama:** oyuncu `TouchPoint`'te elinde nesneyle dururken `E` basılır; 6 sn içinde `Stage == 3`, oyuncu `ToyStart`'a 200 birimden yakın, `CrushedComp` boş ve `bIsGrabbing` false, `WBP_StandHUD_C` ve `WBP_LoadingScreen_C` sayısı 0, `BP_CutsceneDirector` yeniden başlamamış.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `Oba_L`'yi kaba yerleşimle kur: 60x40 m zemin, ortada `CampfireCauldron`, çevrede 1 `OtagRoyal`, 4 `Otag`, 2 `Tent`, 1 `Cart`, 4 `Banner`; ayrıca yarık alanı ve üç işaret noktası. Kendi gökyüzünü ve yönlü ışığını koyma; ateş için yerel ışık kullan. Zeminin 1000 birim altına, bütün alanı kaplayan ve oyuncuyu `RespawnAtCheckpoint`'e gönderen bir tetikleyici koy; `BP_DeathZone` buraya ulaşmaz.
- [ ] **Step 4:** `E` tuşunun boş olduğunu oyunda doğrula (doluysa `F`). İstem yalnızca Stage 2'de, 400 birim içinde ve oyuncu yayayken: `Press E to touch the stone`; kılıçtayken `Dismount to touch the stone`.
- [ ] **Step 5:** `EnterToyNight`: repliği göster ("Uyan. Bu kez gerçekten."), tutulanı bırak, 1,5 sn karart, `Oba_L`'yi `Load Level Instance (by Soft Object)` ile (300000, 0, 2000) noktasına yükle, `OnLevelShown` gelince oyuncuyu taşı, son durağı `ToyStart` yap, Stage 3, aç. Konum `DeathZone_OutOfBounds`'un (x en çok 111000) dışındadır. Yükleme 15 sn'de gelmezse oyuncu heykelde kalır, ekran açılır, istem yeniden çıkar.
- [ ] **Step 6:** `Oba_L`'yi `MapsToCook`'a editör ayarlarından ekle; `git diff` tek satır göstermeli.
- [ ] **Step 7:** Çalıştır, PASS gör; `erlik-toy.png` sakla. **Commit** `feat: toy gecesine geçiş`.

### Task 7: Sabitle sınavı

**Files:**
- Create: `BP_FallingRock`, `BP_RockTrial`, `Tools/ErlikStory/check_trial.py`
- Modify: `Oba_L`

**Interfaces:**
- Consumes: `ToyStart`, `TrialStart`, `TrialEnd`, `SetCheckpoint`, `BP_ErlikEagle.FlyTo`, Görev 1'in `FallSpeed` değeri.
- Produces: `BP_RockTrial.StartTrial()`, `OnRockMissed()`, `OnTrialCompleted` (olay); `SpawnInterval: float = 4`, `ShadowWarning: float = 1.5`, `StepsNeeded: int = 3`, `MissesForHelp: int = 2`.

- [ ] **Step 1: Başarısız doğrulama:** hiç dokunulmadan 2 kaya kırılınca sabit basamak sayısı 1, 6 kaya kırılınca 3 olur; oyuncu ateşe ya da zeminin altına taşınınca ölüm ekranı çıkmaz, `TrialStart`'a döner ve basamak sayısı değişmez; oyuncu `TrialEnd`'e varınca `OnTrialCompleted` bir kez yayınlanır.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** Yarık 1400 birim genişliğinde olsun (koşarak zıplama yaklaşık 850). İçinde ateş ve oyuncuyu `RespawnAtCheckpoint`'e gönderen tetikleyici.
- [ ] **Step 4:** `BP_RockTrial`: yarık üstündeki üç basamak noktasından boş olana sırayla kaya düşürür; önce `ShadowWarning` kadar gölge gösterir. `BP_FallingRock` tutulmadan zemine çarparsa kırılır ve `OnRockMissed` çağırır. Fiziği kapanmış (TAB) kaya basamak sayılır ve kalır. Oyuncuya çarpan kaya öldürmez, geri iter.
- [ ] **Step 5:** `StartTrial` son durağı `TrialStart` yapar. Başta kartal ilk gölgeye konup kalkar, replik: "Düşeni tut. Göğe çivile." Her `MissesForHelp` kaçırmada bir kayayı kendisi sabitler.
- [ ] **Step 6:** Betiği çalıştır, PASS gör. Elle iki kez bitir: bir kez üç basamakla, bir kez tek kayayı X ekseninde uzatarak. `erlik-sinav.png` sakla.
- [ ] **Step 7: Commit** `feat: Sabitle sınavı`.

### Task 8: Uyanış, yemin ve bölüm sonu

**Files:**
- Create: `Tools/ErlikStory/check_oath.py`
- Modify: `BP_ErlikStory`, `WBP_ErlikStory`, `Oba_L`

**Interfaces:**
- Consumes: `OnTrialCompleted`, `ReturnToStatue`, `ShowTitle`.
- Produces: `StartOath()`, `SwearOath()`.

- [ ] **Step 1: Başarısız doğrulama:** sınav bitince en çok 10 sn içinde `Stage == 4`, oyuncu `TouchPoint`'te, giriş sinematiği oynamıyor; 10 sn tuşa basılmazsa Stage 4 kalır; `E` ile Stage 5 olur ve en çok 12 sn sonra açık harita `L_MainMenu`'dür.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** Sınavdan sonra oba ateşi büyür, "Onları kurtaramazsın. Ben de denedim.", kamera oyuncunun yerdeki kendi bedenini gösterir (en çok 4 sn, `SPACE` geçer), kararır, `ReturnToStatue`.
- [ ] **Step 4:** `StartOath`: hareket kapalı, bakış açık; "Kimin kanını istiyorsun?" ve `Press E to swear`. `SwearOath`: el taşa basar, heykelin gözleri ve kristalleri parlar, çatlak efekti, `SetQuest("Find Ülgen")` 3 sn, `ShowTitle`, `L_MainMenu`.
- [ ] **Step 5:** Kalan replikleri bağla: toy başlarken "Bak. Son mutlu gecen.", gök yarılınca "Dua ettiklerin geldi." Altyazı İngilizce karşılığıdır; ses kaydı bu parçada yoktur.
- [ ] **Step 6:** Standalone'da kararma, sınav ve yemin anlarında Escape ile duraklat ve dön: kaya, kartal, altyazı ve kararma durmalı, sonra sürmeli.
- [ ] **Step 7:** Betiği çalıştır, PASS gör; `erlik-yemin.png` sakla. **Commit** `feat: yemin ve bölüm sonu`.

### Task 9: Baştan sona ve paketlenmiş oyun

**Files:**
- Create: `production/qa/evidence/erlik-ilk-parca.md`
- Modify: `design/gdd/stand-arena-level-design.md` (karşılıklı bağlantı)

- [ ] **Step 1:** Yedi doğrulama betiğini sırayla temiz PIE'lerde çalıştır (editör tek olduğu için paralel değil). Beklenen: hepsi PASS, çıktı günlüğünde yeni "Accessed None" yok.
- [ ] **Step 2:** Windows paketi al. Beklenen: cook hatasız, `Oba_L` pakette.
- [ ] **Step 3:** Paketlenmiş oyunu ana menüden başlat, gerçekten 50 düşman öldür ve ana menüye kadar bitir. Bir kez yoldan düş, bir kez ateşe düş.
- [ ] **Step 4:** Tasarım belgesinin "İlk parça" kabul listesini tek tek işaretle; geçmeyeni açıkça yaz.
- [ ] **Step 5: Commit** `docs: Erlik ilk parça kanıtları`.

---

## İlerleme ve kararlar

- **Görev 1:** bitti (`a427067`, rampalar `0144dc8`). Ruling: düşen kaya denemesi Görev 7'ye taşındı; fareyi basılı tutmak betikle verilemiyor. Yanlışsa bedeli `FallSpeed` ayarıdır.
- **Görev 2:** bitti; `check_kill50.py` ve `check_timeup.py` geçiyor.
  - Ruling: `StartTotemStage` parametre almıyor; ölüm yerini Görev 3'te akışın kendisi bulacak. `AddKill` öldüren düşmanı bilmiyor.
  - Ruling: `WBP_ErlikStory` Görev 4'e taşındı; ilk kez orada gerekiyor.
  - Ruling: kalan düşmanlar ölüm efektiyle değil, yerlerine `BP_Soul` bırakılıp silinerek kalkıyor; hepsinin sarsıntı ve ağır çekimi üst üste binerdi.
- **Görev 4 için:** yol rampaları kuruldu; `ErlikPathGate` yolun başına (28500, 9200) konacak.
- **Görev 3:** bitti; `check_totem.py` geçiyor (`601b9cb` ve ardından gelen düzeltme).
  - Ruling: totem modeli `CrimsonMedallion` değil `BalbalGuardian`; ilki aslında bir halı. Yanlışsa model tek özellikle değişir.
  - Ruling: totemi yalnızca oyuncunun o an yönettiği karakter ya da kılıç alır; boş duran kılıç alamaz.
  - Denenmedi: totemi uçan kılıcın üstündeyken almak ve düşmanı normal vuruşla öldürmek (testte boşluğa düşürülüyor).
  - Not: `screenshot()` editör sahnesini çeker, PIE aktörlerini göstermez. Testler giriş sahnesini geçici 2 sn yapar.
- **Kılıç (kullanıcı isteği, başka oturum):** totem alınınca uçan kılıç oyuncunun yanına gelir (`0f08eb5`, `check_sword.py`).
- **Görev 4:** bitti (`6d7801a`); `check_eagle.py` geçiyor. İlk değişiklikten sonra bir kez PIE erken kapandığı için kaldı, ardından iki kez üst üste geçti.
  - Ruling: `ErlikPathGate` yapılmadı; heykele üç yoldan ve kılıçla da çıkılabiliyor, dokunma zaten yalnızca Stage 2'de çalışacak. Yanlışsa bedeli, oyuncunun heykele erken ulaşıp bir şey bulamamasıdır.
  - Ruling: kartal heykelin gözünden değil, heykel yönünde 4500 birimden belirir; gerçek uzaklıktan uçuş 10 sn'yi aşardı.
  - Ruling: 50. düşman testi ortak `scenario.py` başlangıcını kullanır.
  - Yeni replikler taslak: "Fifty souls. Enough to wake me." ve "Follow me."
  - `FadeTo` ve `ShowTitle` henüz yok; Görev 6 ve 8'de eklenecek.

## Sonra yapılacaklar (beklemede)

Kullanıcı kararı, 2026-12-23: kalan işler sonraya bırakıldı. Devamının nasıl olacağını **kullanıcı anlatacak**; o anlatmadan Görev 5-9'a başlanmaz. Anlatımı tasarım belgesiyle çelişirse anlatımı geçerlidir, önce belge ve bu plan güncellenir.

- [ ] Totemden sonra yoldan düşmek ölüm olmasın (Görev 5)
- [ ] Heykele dokunma ve toy gecesine geçiş (Görev 6)
- [ ] Toy gecesinde kaya sabitleme sınavı (Görev 7)
- [ ] Uyanış, yemin, "Find Ülgen", TOYGARD yazısı (Görev 8)
- [ ] Paketlenmiş oyunda baştan sona deneme (Görev 9)
- [ ] Kartalın emirle dalıp düşmanı sersemletmesi ve yoldaki pusu
- [ ] Diğer üç sınav: tut, büyüt/küçült, hepsi
- [ ] Animasyonlu gerçek kartal modeli
- [ ] Elle denenecek: totemi kılıç üstündeyken almak, 50. düşmanı normal vuruşla öldürmek, heykele yolu kendin yürümek
- [ ] Bakılacak: kılıç yol boyunca her saniye çağrılıyor, kartalla birlikte kalabalık mı?
