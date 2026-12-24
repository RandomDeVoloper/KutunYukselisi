# Erlik ve Toy Gecesi — Tasarım Belgesi

**Haritalar:** `Stand_Arena1` (tutorial, arena, heykel), `L_ToyNight` (toy gecesi)
**Durum:** Onaylandı (kullanıcı, 2026-12-23); hikaye güncellendi (kullanıcı, 2026-12-24)
**Karar kayıtları:** `design/wayfinder/hayal-dunyasi/map.md` (2026-12-23 tarihli; hikayede çelişirse bu belge geçerlidir)

**[Ö]** işareti Claude'un önerisi demektir: kullanıcı ayrıca karar vermedi, değiştirilebilir. İşaretsiz kurallar kullanıcının kararıdır ya da onayladığı taslaktandır.

---

## 1. Overview

Stand_Arena'nın tamamı, 50 düşman dahil, tutorialdır. 50. düşman düşünce oyuncu bir totem elde eder. Totem sayesinde taşa hapsedilmiş tanrı Erlik kartala dönüşür ve oyuncunun üstadı olur. Oyuncu, yani Toygard, "Erlik'e git" göreviyle heykele yürür, dokunur ve obasının yok edildiği toy gecesine girer. Son geceyi izler; bu sekansta oynanış yoktur. **Vertical slice (bu sürüm) obadaki son gecenin sekansıyla biter.** Uyanış, yemin ve yıkık obaya gidiş sonraki sürümdedir. Oyuncu bu sürümde bilmez, ama obayı yok eden Erlik'in kendisidir.

**Neden:** Bugün 50 düşman anlamı olmayan bir sayı. Bu bölüm onu, oyuncunun neden savaştığını öğrendiği ana çevirir.

### Hikayenin özü

Kahramanın adı **Toygard**'dır.

**Gerçek (oyuncu bu sürümde öğrenmez):**

- Obayı ve toyu **Erlik** yok etti. O gece Toygard'ı öldüren de odur; sonra onu kendisi diriltti.
- Erlik, Toygard'ı mağarada gerçekten diriltti ve ona obje manipülasyonu gücünü verdi. Bu yalan değildir. Açılıştaki "uyan" sözü onundur **[Ö]**.
- Erlik, Ülgen'e başkaldırdığı için taşa hapsedildi.
- Erlik'in asıl amacı **taştan kurtulmak**. Çok şeyi önceden planladı ve Toygard'ı bunun için kullanıyor.

**Planın işleyişi [Ö]:**

- Mührü Erlik kendisi kıramaz; ancak ölüp dirilmiş bir insan kırabilir. Toygard'ı bu yüzden öldürüp diriltti.
- Toygard'ın bunu isteyerek yapması gerekir. Erlik obayı onda intikam isteği doğurmak için yok etti.
- Her görev mührü biraz daha kırar: 50 düşmandan sonra kartal taştan çıkabilir, yeminde heykel çatlar.
- Erlik taştayken obaya kendisi gidemedi, ona hizmet edenleri gönderdi.

**Erlik'in anlattığı (yalan):**

- Obayı ve toyu diğer tanrılar yok etti, Toygard'ı da onlar öldürdü; ikisinin düşmanı aynıdır.
- Arenadaki düşmanlar o tanrıların askerleridir. Gerçekte kim oldukları açık sorudur.
- Toygard'ı, o da intikamını alamadan öldüğü için seçti **[Ö]**.

### Hikayenin devamı

1. Erlik obanın saldırıya uğradığı anları gösterir, Toygard'a bir hedef verir ve onu yıkık obaya gönderir. Bu sürüm, saldırının gösterildiği son gece sekansıyla biter; hedef ve yıkık oba sonraki sürümdedir.
2. **Yıkık oba.** Toygard her yerde ölüm ve vahşet görür. O geceden kalan çığlıkları duyar; güzel ve acı eski anıları canlanır.
3. **Kayıp ruhlar.** Çığlıkların arasında kayıp ruhlar da vardır ve Toygard'a saldırırlar. Saldıranlardan birinin en yakın arkadaşı **Togan**'ın ruhu olduğu sonradan anlaşılır. Togan, Ramazan'ın hikayesinden (Bengü Yurdun Destanı V4) alınan karakterdir; orada 16 yaşında bir çıraktır, burada ölmüş bir arkadaştır.
4. **Togan'ın ruhu.** Bilincini kazanır, o gece olanları ayrıntısıyla anlatır ve obada Toygard'a ilk yol gösteren o olur. Saldırıyı kimin emrettiğini **bilmez**.
   - Kendini hatırlamaz; Toygard adını söyleyince bilincini kazanır. Toygard onu obada bulduğu iki kaseden ve iki düğümlü ipten tanır **[Ö]**.
   - Saldıranları görmüştür ve nasıl göründüklerini anlatır **[Ö]**.
   - Kartalı görünce huzursuz olur ama nedenini söyleyemez **[Ö]**.
5. **Yabancı iz.** Obada oraya ait olmaması gereken, bir tanrıyı belli eden bir şey bulunur. Ne olduğu önemli değildir. İz, Erlik'in kadim dostu **Uluu Toyon**'a bağlı bir alt tanrıya çıkar. Bu dostluk oyunun kurgusudur, kaynaklarda bulunmadı.
   - Toygard bağı ilk başta bilmez; izi Erlik'in anlattığı düşman tanrılardan birinin sanır **[Ö]**.
   - Obaya saldıranlar bu alt tanrının adamlarıdır **[Ö]**.
6. **Veda.** Togan obada Toygard'la vedalaşır, yolun devamına katılmaz. İz bulunduktan sonra gider **[Ö]**.
7. **Entrikalar.** Toygard izi araştıra araştıra tanrılar arasındaki entrikaların içine girer. Hikayenin ortası budur.
8. **Gerçek ve ilk oyunun sonu.** Erlik bu oyunun sonunda taştan çıkar ve kaçar. Toygard kullanıldığını o anda öğrenir.
   - Bu oyunun son dövüşü Uluu Toyon'a bağlı alt tanrıyladır. Toygard onu yenince intikamını aldığını sanır, ama mührün son parçasını kırmış olur **[Ö]**.
   - Toy gecesi bir kez daha görünür; bu kez Toygard'ı öldürenin Erlik olduğu bellidir **[Ö]**.
9. **Son savaş** Erlik'e karşıdır ve serinin sonundadır. Ayrıntısı henüz planlanmadı.

**Açık sorular (kullanıcı anlatacak):**

- Planın işleyişi yukarıdaki öneri gibi mi olsun?
- Uluu Toyon'a bağlı alt tanrı kim?
- Mührü kıran son iş yukarıdaki öneri gibi alt tanrıyı yenmek mi olsun?

### Hedef olmayanlar

- Yeni bir oyuncu gücü eklemek. Güç zaten obje manipülasyonudur.
- Mağara derslerini yeniden yapmak.
- Son geceden sonraki bölümleri (uyanış ve yemin, yıkık oba, gerçeğin ortaya çıkması, son savaş) yapmak.

### Kaçınılacak olan

- Son gece sekansı dışında uzun, kontrolsüz ara sahne ya da ekranda ders metni. Son gecenin yalnızca izlenmesi kullanıcının kararıdır (2026-12-24).
- Kartalın düşmanları oyuncunun yerine öldürmesi.

Bu iki başlıktaki sınırlar, 3.6'daki öldürmeme kuralı dışında, Claude'un önerisidir **[Ö]**.

---

## 2. Player Fantasy

> "Bu gücün sahibi beni buldu. Benimle aynı düşmanlardan intikam istiyor."

Oyuncu bu sürümde Erlik'e güvenir. Yalan açıklanmaz; yalnızca sonradan anlam kazanacak küçük ipuçları verilir **[Ö]**.

Kahramanın yolculuğu: sıradan dünya (tutorial), çağrı (totem), üstatla karşılaşma (kartal), yola çıkış (heykele yürüyüş), eşik (dokunuş), yıkım (toy gecesi). Yemin sonraki sürümdedir.

---

## 3. Detailed Rules

### 3.1 50. düşman ve totem

1. 50. düşman ölünce maç süresi durur, sayaç ve skor göstergesi kaybolur. TIME'S UP ekranı artık çıkamaz.
2. Arenadaki düşman üretimi durur. Tek istisna, ikinci adımda eklenecek yol pususudur (3.6). Hayatta kalan düşmanlar yıkılıp ruha dönüşür **[Ö]**.
3. Totem 50. düşmanın öldüğü yerde belirir. Orası erişilemezse oyuncunun yakınındaki zeminde belirir **[Ö]**.
4. Oyuncu totemin içinden geçerek alır; yeni tuş yoktur **[Ö]**.
5. 50. düşmandan önce süre biterse bugünkü TIME'S UP ekranı ve yeniden deneme aynen kalır.

Kontrol bütün bu adımlarda oyuncudadır.

### 3.2 Kartal: yol gösteren

1. Totem alınınca heykelin gözlerindeki ışık kartala dönüşür ve oyuncunun yanına iner (kartala dönüşme kullanıcının; ışık ayrıntısı **[Ö]**).
2. Ekranda **"Erlik'e git"** görevi çıkar.
3. Kartal sabit durak noktaları arasında uçar. Oyuncu yaklaşınca bir sonraki durağa geçer, geride kalırsa konduğu yerde bekler **[Ö]**.
4. Konuşurken oyuncu hareket edebilir **[Ö]**.
5. Kartal hasar almaz, düşmanlar onu hedeflemez **[Ö]**.

Heykel Erlik'in taştaki bedenidir, kıpırdamaz; konuşurken gözleri ve kristalleri parlar. Kartal onun dışarı çıkabilen ruhudur **[Ö]**.

### 3.3 Heykele yürüyüş ve dokunuş

1. Yol 50. düşmandan önce kapalı, totem alınınca açıktır **[Ö]**.
2. Oyuncu heykele yaklaşınca dokunma istemi çıkar. Dokununca Erlik "Uyan. Bu kez gerçekten." der, ekran kararır.
3. Karanlıkta toy gecesine geçilir; yükleme ekranı görünmez.

### 3.4 Toy gecesi

Önce ateşler, otağlar ve sofra; sonra gök yarılır, tanrılar saldırır. Oyuncu olanları değiştiremez, oba yine yanar. Bu, Erlik'in gösterdiği halidir: obanın yok edilişi gerçek, saldıranların tanrılar olması yalandır.

Son gece **yalnızca izlenir**; oyuncu kontrol etmez, sınav yoktur. Saldırı **hayal meyal** gösterilir: oyuncu olanı net görmez, kopuk kopuk hatırlar. Her görüntü dumandan çıkar, birkaç saniye kalır, dumana karışır. Sahne sırası (kullanıcı onayladı, 2026-12-24), yaklaşık 50 sn:

| Süre | Görüntü | Ses ve replik |
|---|---|---|
| 0-10 sn | Karanlıkta ateş, çevresinde yüzü seçilmeyen insan gölgeleri, yan yana iki kase | Uzaktan kahkaha, kopuz. "Bak. Son mutlu gecen." |
| 10-15 sn | Kasedeki su titrer, ateş söner gibi olur | Müzik kesilir, sessizlik |
| 15-25 sn | Gök yarılır, soğuk ışık iner; içinde yalnızca dev siluetler | Derin uğultu. "Dua ettiklerin geldi." |
| 25-38 sn | Kısa parçalar: yanan otağ, çadır bezine vuran koşan gölgeler, devrilen sancak, düşüp dönen kase | Boğuk çığlıklar, kalp atışı. "Onları kurtaramazsın. Ben de denedim." |
| 38-46 sn | Toygard'ın gözünden, yerden bakış; Togan'ın gölgesi elini uzatır, dumanda kaybolur | Çığlıklar uzaklaşır, kalp yavaşlar |
| 46-50 sn | Üstüne yüzü görünmeyen bir karaltı eğilir, karanlık | Son kalp atışı, kanat sesi |

- Görünüm: yoğun duman, bulanık kenarlar, soluk ve neredeyse tek renk; yalnızca ateş canlıdır. Kesme yerine duman geçişi ve ağır çekim.
- Hiçbir yüz görünmez; insanlar ve saldıranlar siluettir.
- Sondaki kanat sesi Erlik'in kartalını sezdirir; açıklanmaz.
- Önce geçici model ve seslerle kaba hali kurulur.

**Sınavlar bu sürümden çıkarıldı.** Tut, büyüt/küçült, sabitle ve hepsi sınavlarının ileride başka bir yerde kullanılıp kullanılmayacağı kararlaştırılmadı. Kaya sınavının ayrıntılı kuralları bu belgenin git geçmişindedir (`4e56422`).

Sonda oba tamamen yanar, oyuncu kendi ölümünü görür ve ekran kararır. Öldürenin kim olduğu görünmez **[Ö]**.

### 3.5 Bölüm sonu (vertical slice)

1. Oba tamamen yanar, oyuncu kendi ölümünü görür, ekran kararır (3.4).
2. TOYGARD logosu, ardından siyah üstünde "TO BE CONTINUED" (devam edecek) yazısı, sonra ana menü gelir (kullanıcı onayladı, 2026-12-24). Yeni görev çıkmaz, oyuncu heykele dönmez.

#### Sonraki sürüm: uyanış ve yemin

1. Oyuncu heykelin önünde, eli taşın üstünde uyanır.
2. Erlik "Kimin kanını istiyorsun?" der. Oyuncu tek tuşla elini taşa bastırır.
3. Heykel çatlar, gözleri parlar. Erlik, Toygard'ı yıkık obasına gönderir ve **"Yıkık obaya git"** görevi çıkar.

### 3.6 Kartal savaşta (ikinci adım)

1. Oyuncu bir düşmana nişan alıp boş bir tuşa basar; kartal dalar ve düşmanı sersemletir.
2. Kartal öldürmez. Bitiren hamle oyuncunundur.
3. Her dalıştan sonra bekleme süresi vardır.
4. İlk kullanım, heykele giden yoldaki 5-6 düşmanlık pusudur.
5. Pusuda ölen oyuncu kartalın son durağından başlar, pusu yeniden kurulur, 50 düşman baştan istenmez **[Ö]**.

### 3.7 Ses ve metin

- Erlik Türkçe konuşur, kısa cümlelerle, toplam 12-15 replik.
- Altyazı oyunun arayüz dilinde olur (menü ve dersler bugün İngilizce, açılış altyazıları Türkçe). Bu belgedeki görev adları anlamı verir; ekranda aynı dilde yazılır **[Ö]**.
- İlk parçada geçici kayıt ya da yalnızca altyazı yeterlidir **[Ö]**.

Ton taslağı **[Ö]**:

| An | Replik |
|---|---|
| Dokununca | "Uyan. Bu kez gerçekten." |
| Toy başlarken | "Bak. Son mutlu gecen." |
| Tanrılar saldırınca | "Dua ettiklerin geldi." |
| Oba yanarken | "Onları kurtaramazsın. Ben de denedim." (yalan; sonradan anlam kazanır) |
| Uyanınca (sonraki sürüm) | "Kimin kanını istiyorsun?" |

---

## 4. Formulas

Yeni bir hasar ya da ilerleme formülü yoktur. Sayısal eşikler 7. bölümdedir.

- **Dalış hazır:** `şimdi - son dalış >= bekleme`. Örnek: bekleme 8 sn, son dalış 100. saniyede ise 108. saniyede hazır.
- **Kartal ilerler:** `oyuncunun durağa uzaklığı <= ilerleme mesafesi`. Örnek: mesafe 600 ise 550'de ilerler, 700'de bekler.

---

## 5. Edge Cases

Bu tablodaki bütün kurallar Claude'un önerisidir **[Ö]**.

| Durum | Ne olur |
|---|---|
| Aynı anda birden çok düşman ölür, sayı 50'yi geçer | Totem yalnızca bir kez belirir |
| 50. düşman ile süre aynı anda biter | 50. düşman kazanır, TIME'S UP çıkmaz |
| 50. düşman boşluğa düşerek ölür | Totem oyuncunun yakınındaki zeminde belirir |
| Oyuncu totemi almadan uzaklaşır | Totem yerinde kalır, ışığı uzaktan görünür |
| Oyuncu son düşmanla aynı anda ölür | Ölüm geçerlidir, bugünkü yeniden başlama çalışır |
| Totemden sonra yoldan düşer | Ölmez; kartalın son durağına döner. 50 düşman baştan istenmez |
| Oyuncu uçan kılıçla heykele gider | İzin verilir; kartal en yakın durağa geçer. Dokunmak için iner |
| Oyuncu pusuda ölür (ikinci adım) | Son duraktan başlar, pusu yeniden kurulur |
| Oyuncu duraklatır | Kartal, son gece sekansı ve replikler durur |
| Oyuncu sahneyi atlamak ister | Kontrolsüz anlar bugünkü atlama tuşuyla geçilir; yemin atlanamaz (sonraki sürüm) |

---

## 6. Dependencies

| Sistem | Bugünkü durum | Gereken |
|---|---|---|
| `BP_StandGameMode` (`AddKill`) | 50'de doğrudan `Oba_L` açıyor | Totem adımını başlatmalı |
| `WBP_StandHUD` | 50'de yükleme ekranı gösterip 5 sn sonra `L_Trailer` açmaya çalışıyor | Bu geçiş kaldırılmalı |
| `BP_StandGameMode` (`TryStartMatch`) | İçinde `BP_CutsceneDirector` olmayan her haritada maçı kendiliğinden başlatıyor | Toy gecesinde maç, sayaç ve TIME'S UP başlamamalı |
| Heykel bölgesindeki görünmez duvarlar | `BlockingVolume3` ve çevrede büyük hacimler var; yürüyüşü kesip kesmedikleri denenmedi | Yolu kesiyorlarsa totemden sonra açılmalı |
| `BP_EnemySpawner`, `BP_ArenaTrigger` | Arena girişinde düşman üretimi başlıyor | 50'den sonra durmalı ve yeniden başlamamalı |
| `BP_Telekinezi` | Tutma, ölçekleme, TAB ile sabitleme hazır | Değişmez |
| Ölüm yolu (`UC_HealthComponent`, `BP_DeathZone`, `WBP_Restart`) | Düşünce ölüm ve yeniden başlama | Totemden sonra son durağa döndürmeli |
| `Oba_L` | Neredeyse boş; `MapsToCook` listesinde yok | Yerleşim kurulmalı; paketlemeye girmeli |
| `BP_CutsceneDirector` | `Stand_Arena1` açılınca giriş sinematiği başlıyor | Sonraki sürümde, uyanışta **yeniden başlamamalı** |
| Obanın modelleri | Otag, OtagRoyal, Tent, CampfireCauldron, Cart, Banner var | Hazır |
| Totem modeli | Yok | İlk parçada küçültülmüş BalbalGuardian (CrimsonMedallion aslında halı) |
| Kartal modeli | Projede bulunamadı | İlk parçada geçici model; sonra uçma, konma, bekleme animasyonlu |

İlgili belge: `design/gdd/stand-arena-level-design.md`. Bu belge onaylanınca oraya karşılıklı bağlantı eklenir.

### Yapım yolu seçenekleri

| Yol | Artısı | Eksisi | Sonuç |
|---|---|---|---|
| Baştan sona ince tur | Hikayenin çalıştığını erken gösterir | Her parça önce kaba görünür | **Seçildi**; tek sınav 2026-12-24'te çıkarıldı |
| Önce yalnızca görev ve yürüyüş | En hızlısı, bozuk geçişi düzeltir | Toy gecesi denenemez | Elendi |
| Dört sınavı birden yapmak | Bütün deneyim bir arada | Hata geç fark edilir | Elendi |

### Yapımcıya bırakılanlar

Toy gecesinin ayrı harita mı, aynı harita içine yüklenen bölüm mü olacağı; şart, dönüşte 50 düşmanın ve giriş sinematiğinin tekrarlanmaması. Kartalın hareket yöntemi, dalış tuşu, obanın yerleşimi ve ışığı, müzik ve ortam sesi de yapımcınındır. Renkler `design/art/art-bible.md`'ye uyar: altın yalnızca oyuncunun gücünde, ruhlar turkuaz.

---

## 7. Tuning Knobs

Bütün değerler başlangıç önerisidir **[Ö]**, denenerek değişir.

| Değer | Başlangıç | Aralık | Neyi etkiler |
|---|---|---|---|
| Hedef düşman sayısı | 50 | 20-50 | Tutorialın uzunluğu |
| Kartalın ilerleme mesafesi | 600 birim | 300-1200 | Yürüyüşün temposu |
| Sersemletme (ikinci adım) | 3 sn | 2-5 | Dalışın gücü |
| Dalış beklemesi (ikinci adım) | 8 sn | 5-15 | Dalışın sıklığı |

---

## 8. Acceptance Criteria

### Yapımdan önce

- [ ] Savaş alanından heykelin platformuna yürünebildiği oyunda denendi. Önce görünmez duvarlara (`BlockingVolume`) bakıldı. Yol kapalıysa açılması işe eklendi.

### İlk parça

- [ ] 50. düşmanda totem tam bir kez belirir; `Oba_L` ya da `L_Trailer` kendiliğinden açılmaz.
- [ ] 50. düşmandan sonra TIME'S UP çıkmaz ve yeni düşman gelmez.
- [ ] Totem alınınca kartal gelir, görev yazısı görünür, kartal oyuncuyu heykele kadar götürür.
- [ ] Yoldan düşünce oyuncu son durağa döner, 50 düşmanı baştan öldürmez.
- [ ] Heykele dokununca toy gecesi başlar, yükleme ekranı görünmez.
- [ ] Toy gecesinde düşman sayacı, süre ve TIME'S UP görünmez.
- [ ] Son gece sekansı oyuncu girdisi olmadan baştan sona oynar ve atlama tuşuyla geçilebilir.
- [ ] Hiçbir replik ya da görev yazısı obayı Erlik'in yok ettiğini açıkça söylemez.
- [ ] Son gece sekansı bitince TOYGARD yazısı, "TO BE CONTINUED" yazısı ve ana menü sırayla gelir; heykele dönülmez, yeni görev çıkmaz.
- [ ] 50. düşmandan ana menüye kadar bütün akış paketlenmiş oyunda da takılmadan oynanır.
- [ ] Totem, kartal, toy gecesi ve bölüm sonu ekranlarının görüntüleri `production/qa/evidence/` içinde saklanır.

### İkinci adım

- [ ] Kartal yalnızca emirle dalar, hedefi sersemletir ve hiçbir düşmanı öldürmez.
- [ ] Pusu, kartal kullanılarak ve kullanılmadan bitirilebilir.
