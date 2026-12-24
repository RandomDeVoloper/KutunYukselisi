# Erlik ve Toy Gecesi (İlk Oynanır Parça) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 50. düşmandan ana menüye kadar totem, kartal ve yalnızca izlenen son gece sekansı takılmadan aksın; sürüm bu sekansla bitsin.

**Architecture:** Bütün akışı `Stand_Arena1`'e konan tek bir aktör, `BP_ErlikStory`, aşama numarasıyla yönetir; diğer parçalar ona haber verir. Toy gecesi (`Oba_L`) ayrı harita olarak açılmaz, `Stand_Arena1`'in içine uzak bir noktaya bölüm olarak yüklenir. Böylece 50 düşman silinmez, giriş sinematiği tekrar oynamaz ve `Oba_L`'de maç sayacı başlamaz.

**Tech Stack:** Unreal Engine 5.8, Blueprint, UMG, `unreal-mcp`, Python (`py`) doğrulama betikleri.

**Spec:** `design/gdd/erlik-toy-gecesi.md`

## Global Constraints

- Blueprint-only; C++ yok. `.uasset`/`.umap` yalnızca editörle ya da `unreal-mcp` ile değişir.
- Editör ana klasörü açar: `C:/Users/Niyazi/KutunYukselisi`, bugünkü dal `claude/throw-damage-on-main`. Asset işi orada yapılır. Editör açıkken dal değiştirilmez, tek editör çalışır, aynı anda tek kişi asset düzenler.
- PIE açıkken Blueprint düzenlenmez. Haritayı değiştirmeden önce `is_dirty` ile kaydedilmemiş iş kontrol edilir.
- Commit yalnızca kullanıcı bu planı ve commit adımlarını onayladıysa atılır; push yapılmaz. Yalnızca adı geçen dosyalar eklenir.
- Yeni oyuncu gücü yok. Kartalın dalışı, pusu ve sınavların hiçbiri bu planda yok.
- Altın renk yalnızca oyuncunun gücünde; kartal ve heykel Gök Mavisi `#3E6FA3`, ruhlar turkuaz.
- Erlik'in replikleri Türkçe; ekrandaki görev ve altyazılar İngilizce. Türkçe harf gereken yerde `ToygardText`/`ToygardHeading` fontu kullanılır.
- Ayar değerleri örnekten düzenlenebilir değişkendir: hedef 50, kartal mesafesi 600.
- DSL ile yazılan her grafik geri okunur, kopuk eski düğümler silinir, Blueprint editörde hatasız derlenir.

## Review Focus

- Oyuncu uçan kılıcın üstündeyken totemden geçer ya da heykele varır: totem alınmalı, dokunmak için inmesi istenmeli. (Görev 3, 6)
- Oyuncu elinde nesne tutarken toy gecesine geçer: nesne bırakılmalı, eller kilitli kalmamalı. (Görev 6)
- İki düşman aynı anda ölür ya da 50. ölüm süre bitişiyle çakışır: tek totem, TIME'S UP yok. (Görev 2)
- Oyuncu totemden sonra yoldan düşer: ölüm ekranı değil, son durak. (Görev 5)
- Oyuncu kararma ya da son gece sekansı sırasında duraklatır: her şey durur, dönünce kaldığı yerden sürer. (Görev 8)

## Dosyalar

Yollar `Content/Kutun/` altındadır.

| Dosya | İş |
|---|---|
| Yeni `Gameplay/Erlik/BP_ErlikStory` | Aşama, görev yazısı, son durak, geçişler |
| Yeni `Gameplay/Erlik/BP_ErlikTotem` | Toplanan totem |
| Yeni `Gameplay/Erlik/BP_ErlikEagle` | Duraklar arasında uçan kartal |
| Yeni `Maps/Cinematics/LS_ToyNight` | Son gece sekansı |
| Yeni `Gameplay/Erlik/M_ErlikSpirit` | Mavi, ışıyan ruh materyali |
| Yeni `UI/Widgets/WBP_ErlikStory` | Görev, altyazı, istem, kararma, TOYGARD yazısı |
| Değişir `Core/GameMode/BP_StandGameMode` | `AddKill` artık harita açmaz |
| Değişir `UI/Widgets/WBP_StandHUD` | 50'deki `L_Trailer` geçişi kalkar |
| Değişir `Characters/Enemies/Spawners/BP_EnemySpawner` | `StopSpawning` |
| Değişir `Core/Components/UC_HealthComponent` | Totemden sonra ölüm yerine son durak |
| Değişir `Maps/Stand_Arena1`, `Maps/Oba_L`, `Config/DefaultGame.ini` | Yerleşim, paketleme |
| Yeni `Tools/ErlikStory/*.py` | MCP istemcisi ve doğrulamalar |

**Aşamalar (`Stage`, int):** 0 beklemede, 1 totem düştü, 2 kartalı izle, 3 toy gecesi, 4 yemin (sonraki sürüm, bu planda kullanılmaz), 5 bitti.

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
- Produces: `TryTouchStatue()`, `EnterToyNight()`; `Oba_L` içinde `TargetPoint` etiketi `ToyStart`.

- [ ] **Step 1: Başarısız doğrulama:** oyuncu `TouchPoint`'te elinde nesneyle dururken `E` basılır; 6 sn içinde `Stage == 3`, oyuncu `ToyStart`'a 200 birimden yakın, `CrushedComp` boş ve `bIsGrabbing` false, `WBP_StandHUD_C` ve `WBP_LoadingScreen_C` sayısı 0, `BP_CutsceneDirector` yeniden başlamamış.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `Oba_L`'yi kaba yerleşimle kur: 60x40 m zemin, ortada `CampfireCauldron`, çevrede 1 `OtagRoyal`, 4 `Otag`, 2 `Tent`, 1 `Cart`, 4 `Banner`; ayrıca `ToyStart` işaret noktası. Kendi gökyüzünü ve yönlü ışığını koyma; ateş için yerel ışık kullan. Zeminin 1000 birim altına, bütün alanı kaplayan ve oyuncuyu `RespawnAtCheckpoint`'e gönderen bir tetikleyici koy; `BP_DeathZone` buraya ulaşmaz.
- [ ] **Step 4:** `E` tuşunun boş olduğunu oyunda doğrula (doluysa `F`). İstem yalnızca Stage 2'de, 400 birim içinde ve oyuncu yayayken: `Press E to touch the stone`; kılıçtayken `Dismount to touch the stone`.
- [ ] **Step 5:** `EnterToyNight`: repliği göster ("Uyan. Bu kez gerçekten."), tutulanı bırak, 1,5 sn karart, `Oba_L`'yi `Load Level Instance (by Soft Object)` ile (300000, 0, 2000) noktasına yükle, `OnLevelShown` gelince oyuncuyu taşı, son durağı `ToyStart` yap, Stage 3, aç. Konum `DeathZone_OutOfBounds`'un (x en çok 111000) dışındadır. Yükleme 15 sn'de gelmezse oyuncu heykelde kalır, ekran açılır, istem yeniden çıkar.
- [ ] **Step 6:** `Oba_L`'yi `MapsToCook`'a editör ayarlarından ekle; `git diff` tek satır göstermeli.
- [ ] **Step 7:** Çalıştır, PASS gör; `erlik-toy.png` sakla. **Commit** `feat: toy gecesine geçiş`.

### Task 7: Son gece sekansı

Sahne sırası onaylandı (kullanıcı, 2026-12-24): tasarım belgesi 3.4. Kullanıcı önce kaba halin kurulmasını istedi; heykelden geçiş (Görev 6) sonra bağlanır.

**Files:**
- Create: `Maps/Cinematics/LS_ToyNight`, `Tools/ErlikStory/check_toynight.py`
- Modify: `Oba_L`, `BP_ErlikStory`

**Interfaces:**
- Consumes: `ToyStart`, `EnterToyNight`, `ShowLine`, `FadeTo`.
- Produces: `PlayToyNight()`, `OnToyNightFinished` (olay; bitişte ve atlamada bir kez).

- [ ] **Step 1: Başarısız doğrulama:** Stage 3'te sekans kendiliğinden başlar; oynarken hareket girdisi oyuncuyu yerinden oynatmaz, `WBP_StandHUD_C` ve `WBP_Restart_C` sayısı 0'dır; sekans bitince ve `SPACE` ile atlanınca `OnToyNightFinished` tam bir kez yayınlanır.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `LS_ToyNight`'ı onaylanan sahne sırasıyla kaba kur: hayal meyal, siluet ve dumanla, yaklaşık 50 sn. Hiçbir yüz görünmez.
- [ ] **Step 4:** Replikleri bağla: "Bak. Son mutlu gecen.", "Dua ettiklerin geldi.", "Onları kurtaramazsın. Ben de denedim."
- [ ] **Step 5:** Çalıştır, PASS gör; `erlik-son-gece.png` sakla. **Commit** `feat: son gece sekansı`.

### Task 8: Toy gecesinin sonu ve bölüm sonu

**Files:**
- Create: `Tools/ErlikStory/check_ending.py`
- Modify: `BP_ErlikStory`, `WBP_ErlikStory`, `Oba_L`

**Interfaces:**
- Consumes: `OnToyNightFinished`, `ShowTitle`.
- Produces: `StartEnding()`.

- [ ] **Step 1: Başarısız doğrulama:** son gece sekansı bitince en çok 10 sn içinde `Stage == 5`; oyuncu heykele dönmez, yeni görev yazısı çıkmaz, giriş sinematiği oynamaz; en çok 12 sn sonra açık harita `L_MainMenu`'dür.
- [ ] **Step 2:** Çalıştır, FAIL gör.
- [ ] **Step 3:** `OnToyNightFinished` gelince (bitiş ya da atlama) `StartEnding` bir kez çalışır, ekran karanlık kalır.
- [ ] **Step 4:** Karanlıkta Stage 5, `ShowTitle`, `L_MainMenu`. Uyanış, yemin ve "Go to your ruined camp" görevi sonraki sürümdedir.
- [ ] **Step 5:** Replik altyazılarını denetle. Altyazı İngilizce karşılığıdır; ses kaydı bu parçada yoktur.
- [ ] **Step 6:** Standalone'da kararma, son gece ve bölüm sonu anlarında Escape ile duraklat ve dön: sekans, kartal, altyazı ve kararma durmalı, sonra sürmeli.
- [ ] **Step 7:** Betiği çalıştır, PASS gör; `erlik-son.png` sakla. **Commit** `feat: toy gecesinin sonu ve bölüm sonu`.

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

- **Görev 1:** bitti (`a427067`, rampalar `0144dc8`). Ruling: düşen kaya denemesi Görev 7'ye taşındı; fareyi basılı tutmak betikle verilemiyor. Yanlışsa bedeli `FallSpeed` ayarıdır. Güncelleme (2026-12-24): kaya sınavı çıkarıldığı için bu deneme artık gerekmiyor.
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

- **Görev 7 (son gece sekansı): kaba hali kuruldu, 2026-12-24.** Oyunda iki kez baştan sona oynatıldı; ikinci oynatmadan sonra yalnızca Togan'ın yüksekliği değişti. Görüntü: `production/qa/evidence/erlik-son-gece-kaba.png`.
  - Dosyalar: `Kutun/Maps/L_ToyNight`, `Kutun/Cinematics/ToyNight/` (`LS_ToyNight`, `BP_ToyNight` alt yazılar, `M_Toy*`, `MI_*`).
  - Ruling: `Oba_L` bir harita değil, `L_Trailer`'a eski bir yönlendirme; ona dokunulmadı, `L_ToyNight` açıldı. Görev 6 `Oba_L` yerine bunu açacak.
  - Ruling: sürüm bu sekansla bittiği için heykele dönüş yok; harita `Stand_Arena1` içine yüklenmek yerine kararma sırasında ayrı açılabilir.
  - Ruling: projede hacimsel sis kapalı olduğundan duman, siluetlerin arkasındaki kartlarla (`M_ToyHaze`) veriliyor.
  - Geçici: insan, Togan ve saldıranlar Mongol modeli; kase küre; kanat sesi `SW_Woosh`; çığlık sesi projede yok, yerine savaş narası var.
  - Yapılmadı: atlama tuşu, `OnToyNightFinished`, `check_toynight.py`, `check_toynight.py` dışındaki geçiş işleri Görev 6'da yapıldı.

- **Görev 6 (heykele dokunuş ve geçiş): yapıldı, 2026-12-24.** `Tools/ErlikStory/check_touch.py` geçiyor.
  - `BP_ErlikStory`: `CheckTouch` (0,1 sn'de bir, kartal yola çıkınca başlar), `UpdateTouch`, `EnterToyNight`, `OpenToyNight`; `TouchDistance` 600. E ya da gamepad sol tuşu yalnızca `bTouchRequested` yazar.
  - Dokunma noktası `Perches` listesinin sonuncusu: heykelin dibindeki yeni `ErlikPerch_11`; kartal da oraya konar.
  - Akış: replik, 1,5 sn kararma, 2,5 sn'de `L_ToyNight` açılır. Kılıçtayken `Dismount to touch the stone` çıkar, geçiş olmaz.
  - Gerçek E basışıyla da denendi: `production/qa/evidence/erlik-dokunma.png`. `L_ToyNight` `MapsToCook` listesine eklendi, paket alınmadı.
  - `scenario.py`: oyuncu yere inmeden 50. düşman öldürülünce totem tam altında belirip hemen alınıyordu; test artık inişi bekliyor. Totem, kılıç, kartal, 50 düşman ve süre testleri geçiyor.
  - Denenmedi: gamepad tuşu, kılıç üstündeyken çıkan istem, menüye dönüş, yolu elle yürümek.
  - `BP_ToyNight` sekans bitince `L_MainMenu`'yü açar; TOYGARD yazısı Görev 8'de araya girecek.

- **Görev 8 (bölüm sonu ve atlama): yapıldı, 2026-12-24.** `Tools/ErlikStory/check_ending.py` (`tam` ile atlamadan sonuna kadar).
  - `BP_ToyNight`: `StartEnding` bir kez çalışır (sekans bitince ya da atlanınca), `WBP_ToygardTitle` açılır (logo, ardından "TO BE CONTINUED"), 10,5 sn sonra `L_MainMenu`.
  - Atlama: 2 sn sonra mağaradaki `WBP_Skip` çıkar; boşluk ya da gamepad alt tuşu 1 sn basılı tutulur.
  - Ruling: düz yazı yerine ana menüdeki logo (`T_UI_ToygardNight`) kullanıldı; `ShowTitle` ve `OnToyNightFinished` yapılmadı, işlerini `StartEnding` görüyor.
  - Görüntü: `production/qa/evidence/erlik-son.png`. Denenmedi: tuşu gerçekten basılı tutmak, gamepad, sekansta duraklatma.

- **Görev 5 (düşmek ölüm değil): yapıldı, 2026-12-24.** `Tools/ErlikStory/check_fall.py`; `once` ile totemden önceki düşmenin hâlâ öldürdüğünü denetler.
  - Ruling: `UC_HealthComponent.Die` değişmedi. `BP_DeathZone`, bileşende `bPreventFallDeath` açıksa öldürmek yerine `bFell` yazar; `BP_ErlikStory.CheckFall` (0,1 sn) oyuncuyu geri taşır. Yalnızca düşme yakalanır, başka hasar hâlâ öldürür.
  - Son durak kartaldan değil, oyuncunun yerdeyken 900 birimden yakın geçtiği son `ErlikPerch`'ten alınır; hiç geçmediyse totemin yeridir.
  - `ErlikPerch_11` diğerleri gibi zeminden 130 birim yukarı alındı.
  - Denenmedi: kılıç üstünde düşmek, elinde nesneyle düşmek.

- **Son gecenin iyileştirilmesi, 2026-12-24.** Görüntü: `production/qa/evidence/erlik-son-gece-2.png`; `check_ending.py` iki yoldan geçiyor.
  - Kase: `SM_ToyBowl` (betikle üretildi). Düşen kase artık ters dönüp duruyor.
  - Togan: `SK_ToyTogan`, yerden başını kaldırıp elini uzatır, eli düşer. Karaltı: `SK_ToyKaralti`, eğilip elini uzatır. İkisi de Mongol modelinden Blender'da canlandırıldı.
  - Toyda dört kişi oturuyor (`SK_Kam_SittingIdle`); Toygard ile Togan kütükte, kaseler aralarında.
  - Kanat sesi `SW_ToyWings` üretildi. Çığlık yok; üç savaş narası farklı perdelerde kısık çalıyor.
  - Hacimsel sis bu haritada kapatıldı: grafik ayarına göre görüntü sütlü çıkıyordu.
  - Açık: gerçek çığlık sesi, seslerin kulakla ayarı, ortadaki sahnelerin son halini oyunda görüntülemek (editör penceresi küçültülmüştü, kareler sekans ilerletilerek alındı).

## Sonra yapılacaklar (beklemede)

Kullanıcı kararı, 2026-12-23: kalan işler sonraya bırakıldı. Devamının nasıl olacağını **kullanıcı anlatacak**; o anlatmadan Görev 5-9'a başlanmaz. Anlatımı tasarım belgesiyle çelişirse anlatımı geçerlidir, önce belge ve bu plan güncellenir.

Kullanıcının anlattığı, 2026-12-24 (ayrıntı tasarım belgesinin "Hikayenin özü" ve "Hikayenin devamı" bölümlerinde):

- Kahramanın adı Toygard. Erlik onu gerçekten diriltti ama kullanıyor; obayı yok eden de, o gece Toygard'ı öldüren de Erlik. Amacı taştan kurtulmak.
- **Vertical slice yalnızca obadaki son gecenin sekansıyla biter.** Sekans yalnızca izlenir, kaya sınavı çıkarıldı. Uyanış, yemin ve yıkık oba sonraki sürümdedir.
- Erlik obanın saldırıya uğradığı anları gösterir, hedef verir ve Toygard'ı yıkık obaya gönderir. Eski "Ülgen'i bul" görevinin yerini bu alır.
- Yıkık obada kayıp ruhlar saldırır; en yakın arkadaşı Togan'ın ruhu bilincini kazanıp olanları anlatır, bulunan iz Erlik'in kadim dostu Uluu Toyon'a bağlı bir alt tanrıya ve tanrılar arasındaki entrikalara götürür.
- Erlik ilk oyunun sonunda taştan çıkıp kaçar, Toygard kullanıldığını o anda öğrenir; son savaş Erlik'e karşıdır ve serinin sonundadır. Yıkık oba ve sonrası bu planın dışında.
- Bitmiş Görev 1-4 bu karardan etkilenmez. Görev 5-9 kullanıcı "başla" diyene kadar bekler.

- [x] Totemden sonra yoldan düşmek ölüm olmasın (Görev 5)
- [x] Heykele dokunma ve toy gecesine geçiş (Görev 6)
- [ ] Son gece sekansı, yalnızca izlenir (Görev 7): kaba hali hazır, model ve sesler geçici
- [x] Toy gecesinin sonu, TOYGARD yazısı, ana menü (Görev 8)
- [ ] Sonraki sürüm: uyanış, yemin, "Go to your ruined camp"
- [ ] Paketlenmiş oyunda baştan sona deneme (Görev 9)
- [ ] Kartalın emirle dalıp düşmanı sersemletmesi ve yoldaki pusu
- [ ] Karar bekliyor: çıkarılan sınavlar (tut, büyüt/küçült, sabitle, hepsi) ileride kullanılacak mı?
- [ ] Animasyonlu gerçek kartal modeli
- [ ] Elle denenecek: totemi kılıç üstündeyken almak, 50. düşmanı normal vuruşla öldürmek, heykele yolu kendin yürümek
- [ ] Bakılacak: kılıç yol boyunca her saniye çağrılıyor, kartalla birlikte kalabalık mı?
