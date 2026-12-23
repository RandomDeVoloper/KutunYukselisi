# Erlik ve Toy Gecesi — Tasarım Belgesi

**Haritalar:** `Stand_Arena1` (tutorial, arena, heykel), `Oba_L` (toy gecesi)
**Durum:** Onaylandı (kullanıcı, 2026-12-23)
**Karar kayıtları:** `design/wayfinder/hayal-dunyasi/map.md`

**[Ö]** işareti Claude'un önerisi demektir: kullanıcı ayrıca karar vermedi, değiştirilebilir. İşaretsiz kurallar kullanıcının kararıdır ya da onayladığı taslaktandır.

---

## 1. Overview

Stand_Arena'nın tamamı, 50 düşman dahil, tutorialdır. 50. düşman düşünce oyuncu bir totem elde eder. Totem sayesinde taşa hapsedilmiş tanrı Erlik kartala dönüşür ve oyuncunun üstadı olur. Oyuncu "Erlik'e git" göreviyle heykele yürür, dokunur ve obasının yok edildiği toy gecesine girer. Orada obje gücünü o gecenin içinde kullanır, uyanınca intikam yemini eder. Asıl hikaye, yani diğer tanrılardan intikam, burada başlar.

**Neden:** Bugün 50 düşman anlamı olmayan bir sayı. Bu bölüm onu, oyuncunun neden savaştığını öğrendiği ana çevirir.

### Hikayenin özü

- Bizi ve obamızdaki toyu diğer tanrılar öldürdü. Erlik bizi mağarada diriltti ve obje manipülasyonu gücünü verdi. Açılıştaki "uyan" sözü onundur **[Ö]**.
- Erlik, Ülgen'e başkaldırdığı için taşa hapsedildi. Arenadaki düşmanlar o tanrıların askerleridir.
- Erlik bizi seçti, çünkü biz de intikamımızı alamadan öldük **[Ö]**. Hikayeyi kendi tarafından anlatır; tamamen doğru olup olmadığı bu sürümde açık kalır **[Ö]**.

### Hedef olmayanlar

- Yeni bir oyuncu gücü eklemek. Güç zaten obje manipülasyonudur.
- Mağara derslerini yeniden yapmak.
- Yeminden sonraki bölümü (Ülgen) yapmak.

### Kaçınılacak olan

- Uzun, kontrolsüz ara sahne ya da ekranda ders metni. Oyuncu hikayeyi oynarken duyar.
- Kartalın düşmanları oyuncunun yerine öldürmesi.

Bu iki başlıktaki sınırlar, 3.6'daki öldürmeme kuralı dışında, Claude'un önerisidir **[Ö]**.

---

## 2. Player Fantasy

> "Bu gücün sahibi beni buldu. Benimle aynı düşmanlardan intikam istiyor."

Kahramanın yolculuğu: sıradan dünya (tutorial), çağrı (totem), üstatla karşılaşma (kartal), yola çıkış (heykele yürüyüş), eşik (dokunuş), sınavlar (toy gecesi), yemin.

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

Önce ateşler, otağlar ve sofra; sonra gök yarılır, tanrılar saldırır. Oyuncu olanları değiştiremez, oba yine yanar.

**Üstat burada da yanındadır.** Kartal toy gecesinde görünür, her sınavın başına konar, ne yapılacağını hareketiyle ve kısa sözüyle öğretir **[Ö]**. Toy gecesinde savaşmaz; kılıçla uçma da yoktur **[Ö]**.

| Sınav | Oyuncu ne yapar | Ne zaman yapılır |
|---|---|---|
| Tut | Yıkılan otağın direklerini kaldırıp yol açar | Sonra |
| Büyüt / küçült | Kalkanı büyütüp gökten yağan ateşe siper eder | Sonra |
| **Sabitle** | Düşen kayaları havada dondurur | **İlk parça** |
| Hepsi | Tanrıların muhafızını ezer | Sonra |

**Sabitle sınavının kuralı [Ö]:**

1. Yolun ortasında ateş dolu bir yarık vardır, atlayarak geçilemez.
2. Yarığın üstüne tek tek kaya düşer. Düşeceği yer önceden yerde gölgeyle belli olur.
3. Oyuncu kayayı düşerken tutar ve TAB ile sabitler. Sabitlenen kaya basamak olur ve yerinde kalır.
4. Üç basamak yarığı geçmeye yeter. Yere çarpan kaya kırılır, yenisi düşer; kaya bitmez.
5. Sınavın başında kartal ilk kayanın gölgesine konup kalkar ve kısa bir sözle ne yapılacağını anlatır. Oyuncu iki kaya kaçırırsa bir kayayı havada kendisi yakalar; o kaya basamak olarak kalır. Yardım, her iki kaçırmada bir yinelenir.
6. Tek bir kayayı uzatıp yarığın üstüne sabitlemek de geçerli çözümdür. Mağarada öğrenileni kullanan oyuncu cezalandırılmaz.

Karşıya geçince oba tamamen yanar, oyuncu kendi ölümünü görür ve ekran kararır.

### 3.5 Uyanış, yemin ve bölüm sonu

1. Oyuncu heykelin önünde, eli taşın üstünde uyanır.
2. Erlik "Kimin kanını istiyorsun?" der. Oyuncu tek tuşla elini taşa bastırır.
3. Heykel çatlar, gözleri parlar. **"Ülgen'i bul"** görevi çıkar.
4. TOYGARD yazısı, ardından ana menü. Bu sürüm burada biter.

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
| Oba yanarken | "Onları kurtaramazsın. Ben de denedim." |
| Uyanınca | "Kimin kanını istiyorsun?" |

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
| Toy gecesinde ateşe düşer ya da kaya çarpar | Ölmez; yarığın başına döner, sabitlenen kayalar kalır |
| Oyuncu uçan kılıçla heykele gider | İzin verilir; kartal en yakın durağa geçer. Dokunmak için iner |
| Oyuncu pusuda ölür (ikinci adım) | Son duraktan başlar, pusu yeniden kurulur |
| Oyuncu duraklatır | Kayalar, kartal ve replikler durur |
| Oyuncu sahneyi atlamak ister | Kontrolsüz anlar bugünkü atlama tuşuyla geçilir, yemin atlanamaz |

---

## 6. Dependencies

| Sistem | Bugünkü durum | Gereken |
|---|---|---|
| `BP_StandGameMode` (`AddKill`) | 50'de doğrudan `Oba_L` açıyor | Totem adımını başlatmalı |
| `WBP_StandHUD` | 50'de yükleme ekranı gösterip 5 sn sonra `L_Trailer` açmaya çalışıyor | Bu geçiş kaldırılmalı |
| `BP_StandGameMode` (`TryStartMatch`) | İçinde `BP_CutsceneDirector` olmayan her haritada maçı kendiliğinden başlatıyor | Toy gecesinde maç, sayaç ve TIME'S UP başlamamalı |
| Heykel bölgesindeki görünmez duvarlar | `BlockingVolume3` ve çevrede büyük hacimler var; yürüyüşü kesip kesmedikleri denenmedi | Yolu kesiyorlarsa totemden sonra açılmalı |
| `BP_EnemySpawner`, `BP_ArenaTrigger` | Arena girişinde düşman üretimi başlıyor | 50'den sonra durmalı ve yeniden başlamamalı |
| `BP_Telekinezi` | Tutma, ölçekleme, TAB ile sabitleme hazır | Değişmez; düşen kayada denenmeli |
| Ölüm yolu (`UC_HealthComponent`, `BP_DeathZone`, `WBP_Restart`) | Düşünce ölüm ve yeniden başlama | Totemden sonra son durağa döndürmeli |
| `Oba_L` | Neredeyse boş; `MapsToCook` listesinde yok | Yerleşim kurulmalı; paketlemeye girmeli |
| `BP_CutsceneDirector` | `Stand_Arena1` açılınca giriş sinematiği başlıyor | Uyanışta **yeniden başlamamalı** |
| Obanın modelleri | Otag, OtagRoyal, Tent, CampfireCauldron, Cart, Banner var | Hazır |
| Totem modeli | Yok | İlk parçada küçültülmüş BalbalGuardian (CrimsonMedallion aslında halı) |
| Kartal modeli | Projede bulunamadı | İlk parçada geçici model; sonra uçma, konma, bekleme animasyonlu |

İlgili belge: `design/gdd/stand-arena-level-design.md`. Bu belge onaylanınca oraya karşılıklı bağlantı eklenir.

### Yapım yolu seçenekleri

| Yol | Artısı | Eksisi | Sonuç |
|---|---|---|---|
| Baştan sona ince tur, tek sınav | Hikayenin çalıştığını erken gösterir | Her parça önce kaba görünür | **Seçildi** |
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
| Kayalar arası süre | 4 sn | 2-6 | Sınavın baskısı |
| Gölge uyarısı | 1,5 sn | 1-3 | Tepki süresi |
| Gereken basamak | 3 | 2-5 | Sınavın uzunluğu |
| Yardım için kaçırılan kaya | 2 | 1-4 | Takılma |
| Sersemletme (ikinci adım) | 3 sn | 2-5 | Dalışın gücü |
| Dalış beklemesi (ikinci adım) | 8 sn | 5-15 | Dalışın sıklığı |

---

## 8. Acceptance Criteria

### Yapımdan önce

- [ ] Savaş alanından heykelin platformuna yürünebildiği oyunda denendi. Önce görünmez duvarlara (`BlockingVolume`) bakıldı. Yol kapalıysa açılması işe eklendi.
- [ ] Düşen bir nesnenin tutulup TAB ile sabitlenebildiği ve üstünde durulabildiği denendi.

### İlk parça

- [ ] 50. düşmanda totem tam bir kez belirir; `Oba_L` ya da `L_Trailer` kendiliğinden açılmaz.
- [ ] 50. düşmandan sonra TIME'S UP çıkmaz ve yeni düşman gelmez.
- [ ] Totem alınınca kartal gelir, görev yazısı görünür, kartal oyuncuyu heykele kadar götürür.
- [ ] Yoldan düşünce oyuncu son durağa döner, 50 düşmanı baştan öldürmez.
- [ ] Heykele dokununca toy gecesi başlar, yükleme ekranı görünmez.
- [ ] Toy gecesinde düşman sayacı, süre ve TIME'S UP görünmez.
- [ ] Kartal toy gecesinde görünür ve Sabitle sınavını başında öğretir.
- [ ] Yarık, üç basamakla da tek uzatılmış kayayla da geçilebilir.
- [ ] Üç kaya sabitlenince yarık geçilebilir. Hiç yapamayan oyuncu da kartalın yardımından sonra sınavı bitirebilir.
- [ ] Uyanışta giriş sinematiği baştan oynamaz.
- [ ] Yemin tuşa basmadan tamamlanmaz; ardından TOYGARD yazısı ve ana menü gelir.
- [ ] 50. düşmandan ana menüye kadar bütün akış paketlenmiş oyunda da takılmadan oynanır.
- [ ] Totem, kartal, toy gecesi ve yemin ekranlarının görüntüleri `production/qa/evidence/` içinde saklanır.

### İkinci adım

- [ ] Kartal yalnızca emirle dalar, hedefi sersemletir ve hiçbir düşmanı öldürmez.
- [ ] Pusu, kartal kullanılarak ve kullanılmadan bitirilebilir.
