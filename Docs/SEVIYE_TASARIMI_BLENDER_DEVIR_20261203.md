# Seviye Tasarımı — Blender Devir Dokümanı

**Tarih:** 2026-12-03
**Devralan:** Codex (Blender'da modelleyecek)
**Kapsam:** `Stand_Arena` blockout → oynanabilir seviye. Blender'da üretilecek
blockout kiti ve eksik proplar.

---

## 0. ÖNCE BUNU OKU

- Proje **Blueprint-only UE 5.8**. `Source/` ve C++ modülü yok.
- `.uasset` / `.umap` dosyaları metin olarak okunamaz/düzenlenemez. Hook'lar
  `Edit(**/*.uasset)` ve `Edit(**/*.umap)` çağrılarını reddeder.
- **Repoda hiç `.blend` dosyası yok.** Şu ana kadarki proplar Meshy (AI) ve
  Fab/Megascans'ten geldi. **İlk elle modellenen asset'leri sen üreteceksin** —
  yani Blender tarafındaki klasör ve dosya düzenini de sen kuracaksın.
- Kaynak dosya konumu önerisi: `Tools/Blender/` altında `.blend`, export edilen
  `.fbx` → `Content/Kutun/Environment/Props/<Prop>/`. **Yeni `.fbx` eklemeden önce
  kullanıcıya sor** — `Content/` altındaki kaynak dosyalar auto-reimport
  tarafından izleniyor (CLAUDE.md: kaynak silmek asset'i siliyor).
- Git LFS zorunlu: `.fbx`, `.png`, `.uasset`, `.umap` LFS'ten geçiyor.
- **Editör açıkken branch değiştirme.**
- Çalışma protokolü: Soru → Seçenek → Karar → Taslak → Onay
  (`Docs/COLLABORATIVE-DESIGN-PRINCIPLE.md`).

### Okuman gereken iki doküman

| Doküman | Ne için |
|---|---|
| `design/gdd/stand-arena-level-design.md` | Bölge düzeni, akış, düşman yerleşimi, kabul kriterleri |
| `design/art/art-bible.md` | §3 şekil dili, §4 renk paleti, §6 çevre dili, §8 asset standartları |

Bu doküman o ikisini **tekrar etmiyor**, aralarındaki boşluğu dolduruyor:
ölçüler ve Blender pipeline'ı.

---

## 1. Bu oyunun seviye tasarımını neden normal bir 3. şahıs oyundan farklı yapan şey

Dört mekanik, blockout'un her kararını etkiliyor:

### Telekinezi erişimi 40 metre (`MaxPullDistance = 4000`)

Oyuncu **40 m uzaktaki** bir nesneyi tutup kendine çekebiliyor. Bunun seviye
tasarımına çevirisi:

- **Görüş hattı = silah hattı.** Oyuncunun 40 m içinde görebildiği her tutulabilir
  nesne potansiyel bir silahtır. Açık arena = maksimum güç; dar koridor =
  telekinezinin kısıtlanması.
- Zorluk ayarlamak için düşman eklemek yerine **görüş hattını kapatmak** daha
  etkili bir araç. Oyuncuyu zorlamak istiyorsan tutulabilir nesneleri görüşten
  çıkar, alanı daraltma.
- Bir alanı "güçsüz hissettirmek" istiyorsan tutulabilir nesne koymayı bırak;
  duvar koymaya gerek yok.

### Ölçekleme 10x'e kadar

`CrushTargetScale` üst sınırı **10**. 1 m'lik bir sandık 10 m olabiliyor.

- Dövüş alanlarının **üstü açık ya da çok yüksek** olmalı; yoksa büyütülen nesne
  tavana girer ve fizik patlar.
- Arena tavanı: **açık gökyüzü tercih**. Kapalıysa en az 1200 cm.
- Tutulabilir propların UV dikişleri 10x'te görünür olmamalı → dikişleri alt/arka
  yüze koy (art bible §8).

### Ezme (crush) Y eksenini gerektirir

Ezme yalnızca **Y ekseni açıkken** çalışıyor (CLAUDE.md, `S_ScaleUP/Down`).
Tutulabilir propların **Y ekseni kendi uzun ekseni** olacak şekilde modellenmesi
ezme hissini okunur yapar. Bu bir modelleme kuralı, oyuncuya anlatılmıyor.

### Kılıç fırlatma / geri çağırma (`SwordThrowForce = 5000`)

Kılıç uzağa gidiyor ve geri dönüyor. Geri dönüş yolunda **ince, delikli
geometri bırakma** (parmaklık, dal) — kılıç takılır. Art bible §3 zaten ince
formları tutulamaz yapıyor; aynı kural kılıç yolu için de geçerli.

---

## 2. Ölçüler — blockout'un temel birimi

Bunlar `BP_Telekinezi` üzerinden **ölçüldü** (2026-12-03, MCP ile), tahmin değil.

### Ham değerler

| Özellik | Değer | Kaynak |
|---|---|---|
| Kapsül yarı yükseklik | 95.82 cm | `CollisionCylinder` |
| Kapsül yarıçap | 45.53 cm | `CollisionCylinder` |
| Yürüme hızı | 1000 cm/s | `MaxWalkSpeed` |
| İvme | 1500 cm/s² | `MaxAcceleration` |
| Zıplama hızı | 500 cm/s | `JumpZVelocity` |
| Yerçekimi ölçeği | 1 (→ 980 cm/s²) | `GravityScale` |
| Maks. basamak | 45 cm | `MaxStepHeight` |
| Yürünebilir eğim | 44.77° | `WalkableFloorAngle` |
| Hava kontrolü | 0.35 | `AirControl` |
| Eğilmiş yarı yükseklik | 40 cm | `CrouchedHalfHeight` |

### Türetilmiş değerler (hesaplandı)

| Değer | Hesap | Sonuç |
|---|---|---|
| Oyuncu boyu | 95.82 × 2 | **191.6 cm** |
| Oyuncu çapı | 45.53 × 2 | **91.1 cm** |
| Zıplama yüksekliği | 500² / (2 × 980) | **127.6 cm** |
| Tepe noktası süresi | 500 / 980 | 0.51 s |
| Havada kalma | 0.51 × 2 | **1.02 s** |
| Yatay zıplama (tam hız) | 1000 × 1.02 | **~10.2 m** |
| Zıplayınca ulaşılan tavan | 191.6 + 127.6 | **319.2 cm** |

### Blockout kural tablosu — bu tabloyu ezberle

| Öğe | Kural | Neden |
|---|---|---|
| **Tavan (yürüme)** | min **200 cm** | Kapsül 191.6 cm |
| **Tavan (zıplama serbest)** | min **330 cm** | 319.2 + pay; altında kafa vurur |
| **Tavan (dövüş + 10x ölçekleme)** | açık gökyüzü, kapalıysa **1200 cm+** | Büyütülen nesne |
| **Kapı/geçit genişliği** | min **120 cm** | Çap 91.1 + pay |
| **Koridor (tek yön)** | min **150 cm** | Rahat hareket |
| **Koridor (dövüş)** | min **300 cm** | Yan adım + kılıç salınımı |
| **Yürünerek çıkılan basamak** | **≤ 45 cm** | `MaxStepHeight` |
| **Merdiven basamağı** | 30–40 cm | 45'in altında kalsın, güvenli |
| **Zıplanarak çıkılan platform** | **≤ 127 cm** | Zıplama yüksekliği |
| **BELİRSİZ BÖLGE — kullanma** | 128–175 cm | Çıkılır gibi görünür, çıkılmaz. Oyuncuyu kandırır. |
| **Kesin engel / tırmanılamaz** | **≥ 180 cm** | Zıplama + pay |
| **Siper (üstüne çıkılabilir)** | 100–120 cm | Göğüs hizası, zıplanabilir |
| **Siper (üstüne çıkılamaz)** | 180 cm+ | Yukarıdaki kural |
| **Yürünebilir rampa** | **≤ 44°** | `WalkableFloorAngle` 44.77° |
| **Duvar sayılan eğim** | ≥ 46° | Kaymaya başlar |
| **Güvenle zıplanan boşluk** | **≤ 6 m** | Yavaş yaklaşmada da geçilir |
| **Riskli boşluk** | 6–10 m | Yalnız tam hızda; ceza varsa kullan |
| **Kesin geçilemez boşluk** | **≥ 12 m** | 10.2 m teorik maksimum + pay |

> **En sık yapılan hata:** 150 cm'lik bir platform koymak. Oyuncu boyunun altında
> olduğu için "çıkılır" görünüyor, ama zıplama 127.6 cm. Oyuncu 5 kez dener,
> başaramaz, seviyeyi suçlar. **128–175 cm aralığını hiç kullanma.**

---

## 3. Seviye tasarımı ilkeleri — bu oyuna uygulanmış hali

Art bible §1 İlke 4 zaten şunu söylüyor: *"Bozkır yataydır, kutsal ve tehlikeli
olan dikeydir."* Blockout'a çevirisi:

### Okunurluk

- **Her kompozisyonda en fazla 1 baskın dikey** (art bible §3). Oyuncunun gözü
  nereye gitsin istiyorsan oraya dikey koy: mağara ağzı, balbal sırası, totem.
- Hedef yön her zaman **siluetten** anlaşılmalı, ok veya yazıdan değil.
- Ufuk çizgisi asla tamamen kapanmaz (art bible §6) — oyuncu nerede olduğunu
  bilmeli.

### Dövüş alanı geometrisi

- **Düz, okunur zemin.** Engebeli arazi telekinezi fiziğini öngörülemez yapar;
  fırlatılan nesne tümsekte zıplar. Dövüş alanının zemini düz olsun, engebe
  kenarlarda kalsın.
- **Köşe yok, kaçış var.** 12-13 düşmanla aynı alandayız (GDD §3). Oyuncunun
  sıkışabileceği çıkmaz köşe bırakma; her alanın en az 2 çıkışı olsun.
- **Tutulabilir nesne yoğunluğu: her 10×10 m'de 2–4** (art bible §6). Bu bir
  mühimmat bütçesi — altında oyuncu silahsız kalır, üstünde alan dağınık olur.
- Dekor propu ≤ tutulabilir sayısının 2 katı.

### Pacing — GDD §4'ün geometriye çevirisi

```
Spawn → [Tutorial A, dar] → Geçiş kapısı → [reveal] → Arena, geniş
```

- **Daralma → genişleme.** Tutorial koridoru dar (150–300 cm) olsun ki arena
  geniş hissettirsin. Kontrast olmadan "geniş" diye bir şey yok.
- **Geçiş kapısı bir çerçeve.** Oyuncu arenayı ilk kez kapının içinden görsün;
  kapı genişliği 300–400 cm, yüksekliği 400 cm+ (anıtsal, dikey).
- Kapıdan sonra geri dönüş yok (GDD §3 Bölge B) — geometri bunu söylemeli
  (çöken kemer, tek yönlü iniş), kilitli kapı değil.

### Tutorial bölgesi — GDD'nin açık kuralı

- Tetikleyiciler `PlayerStart`'ın **en az 500 ünite uzağında** (GDD §3).
  `PlayerStart` üzerine trigger koymak ilk adımı atlatıyor.
- Her adımın hedefi görüş alanında olsun: fırlatma dersinde fırlatılacak nesne
  ve vurulacak hedef aynı karede.

---

## 4. Mevcut durum — ne var, ne yok

### Haritalar

`Content/Kutun/Maps/`: `Stand_Arena` (ana), `Oba_L`, `L_Main3DMenu`, `L_Trailer`,
`deneme`. **Ayrı bir `L_Cave` haritası yok** — mağara `Stand_Arena` içinde.

### Mağara

- Mesh: `Content/Fab/Grotto_Cavern_Cave/SM_Cave_New` (Fab marketplace).
- Materyal: `Kutun/Environment/Materials/M_CaveDarkStone`.
- Ses: `Kutun/Audio/BP_CaveAmbience` + `SW_Cave*`.
- Sinematik: `Kutun/Maps/Cinematics/LS_CaveOpening`.
- **Durum: blockout tamam, içi ayarlanacak.** Mağara mesh'i hazır geldiği için
  **Blender'da mağara modelleme.** İçine girecek proplar senin işin.

### Mevcut proplar (`Content/Kutun/Environment/Props/`)

```
BalbalGuardian  Banner       CampfireCauldron  Cart         CrimsonMedallion
Fence           FirePit      Firewood          Laundry      LogBench
Mountain        Otag         OtagGround        OtagRoyal    SpearRack
Tent            Torch        TrainingDummy     TreasureChest
```

### GDD'nin istediği ama OLMAYAN proplar

GDD §3'ü mevcut envantere karşı denetledim. Eksikler:

| İhtiyaç | GDD yeri | Not |
|---|---|---|
| **Ahşap fıçı** | Bölge A, fırlatma hedefi | Tutulabilir, kompakt |
| **Ahşap küp / sandık** | Bölge A, fırlatma hedefi | `TreasureChest` var ama o hazine sandığı — sade kasa gerek |
| **Barikat** | Bölge A, kılıç pratiği | Kırılabilir hissi |
| **Bizans kolonu (sağlam)** | Bölge C | Dikey, art bible §4 Bizans aksanı |
| **Bizans kolonu (yıkık)** | Bölge C | Yatık, tutulabilir boyutta parça |
| **Dağılmış kalkan / silah / iskelet** | Bölge C, atmosfer | Tutulamaz dekor |
| **Modüler platform** | Bölge C, taktiksel konum | Ölçü için §2 tablosu |
| **Taş koridor duvarı (modüler)** | Bölge A | Blockout kiti, aşağıda |

> `Mountain` ve `Fence` var — arazi sınırı ve çit için yeniden modelleme yapma.

---

## 5. Blender → Unreal pipeline

### Blender sahne ayarı (bir kez, her dosyada)

**Scene Properties → Units:**

| Ayar | Değer |
|---|---|
| Unit System | Metric |
| Unit Scale | **0.01** |
| Length | Centimeters |

Bu ayarla **1 Blender birimi = 1 cm = 1 Unreal birimi** ve Blender grid'i Unreal
grid'iyle örtüşür. §2'deki bütün sayıları doğrudan Blender'a yazabilirsin.

### Grid ve modülerlik

- Her şeyi **10 cm grid**'e snap'le.
- Modüler parçalar **100 cm (1 m) katlarında** olsun — Unreal'in varsayılan snap
  değerleri 1 / 5 / 10 / 50 / 100 / 500 / 1000, yani 100'ün katları sorunsuz dizilir.
- Modüler parçanın pivotu **köşede** (dizilebilsin), tek propun pivotu **tabanda
  ortada** (art bible §8).

### Yönelim ve transform

- Blender'da nesne **-Y yönüne** bakacak şekilde modelle → Unreal'de **+X ileri**
  olur (art bible §8 kuralı).
- Export öncesi **bütün transformları uygula**: `Ctrl+A → All Transforms`.
  Rotation 0,0,0 ve Scale 1,1,1 olmalı.
- Normalleri kontrol et (`Overlay → Face Orientation`, kırmızı yüz = ters).
  Ters/kırık yüzey kabul edilmiyor (art bible §6).

### FBX export ayarları

| Bölüm | Ayar | Değer |
|---|---|---|
| Include | Limit to | Selected Objects |
| Include | Object Types | Mesh (+ Armature varsa) |
| Transform | Scale | **1.00** |
| Transform | Apply Scalings | **FBX All** |
| Transform | Forward | **-Y Forward** |
| Transform | Up | **Z Up** |
| Transform | Apply Unit | ✔ |
| Geometry | Smoothing | **Face** veya **Edge** (asla Off) |
| Geometry | Tangent Space | ✔ |
| Geometry | Apply Modifiers | ✔ |

> **Smoothing = Off** en sık yapılan hata: Unreal smoothing group bulamayınca
> mesh'i fasetli import eder.

### Collision

Collision'ı FBX'in içinde gönder, Unreal'de elle çizme. Adlandırma:

| Önek | Şekil |
|---|---|
| `UCX_<MeshAdı>_01` | Convex hull (**kapalı ve convex olmalı**) |
| `UBX_<MeshAdı>_01` | Kutu |
| `USP_<MeshAdı>_01` | Küre |
| `UCP_<MeshAdı>_01` | Kapsül |

Import sırasında **Auto Generate Collision kapalı** olsun, yoksa Unreal kendi
hull'unu üretip seninkini yok sayar.

- Tutulabilir proplar: basit collision şart (fizik simülasyonu için). 1–3 convex
  hull yeterli, mesh'in kendisini collision yapma.
- Statik çevre: `UCX_` ile sadeleştir; Nanite açıksa collision ayrı yine gerekli.

### Adlandırma ve klasör

Art bible §8 kuralı, yeni kural icat etme:

```
Content/Kutun/Environment/Props/<Prop>/
    SM_<Prop>.uasset
    M_<Prop>.uasset  veya  MI_<Prop>.uasset
    T_<Prop>_BaseColor.uasset
    T_<Prop>_Normal.uasset
    T_<Prop>_ORM.uasset        (R=AO, G=Roughness, B=Metallic)
```

Doku sıkıştırma: BaseColor BC7 (sRGB açık), Normal BC5 (sRGB kapalı),
ORM/Mask Masks (sRGB kapalı).

### Bütçeler (art bible §8)

| Kategori | LOD0 üçgen | Doku |
|---|---|---|
| Tutulabilir / kahraman prop | 5–20k | 1024 (maks 2048) |
| Küçük dekor prop | — | 512 (maks 1024) |
| Statik çevre propu | 20–200k, Nanite açık | — |
| Silah `SM_` | 3–8k | 1024 |

Texel density: çevre 256–512 px/m, kahraman prop 512 px/m. **Yan yana duran iki
prop arasında 2x'ten fazla fark olmaz.**

### Materyal

- Her `MI_` proje master `M_`'inden türer. **Prop başına yeni master material
  yasak.**
- Prop ≤2 materyal slotu, modüler çevre 1.
- **Emissive yok** — dünya mat. Emissive yalnızca Kut Altını / Ruh Turkuazı /
  Kan Kızılı telegraph için (art bible §4).
- Albedo sRGB **30–240** aralığında. Saf siyah ve kar beyazı Lumen'de patlar.

---

## 6. Önerilen ilk iş: modüler blockout kiti

Hiç `.blend` olmadığı için önce bir kit kur; sonraki her seviye işi bunun üstüne
biner. Ölçüler §2 tablosundan türetildi.

| Parça | Ölçü (cm) | Gerekçe |
|---|---|---|
| `SM_BlockFloor_400` | 400 × 400 × 20 | Taban modülü |
| `SM_BlockWall_400` | 400 × 20 × 400 | 400 > 319 zıplama erişimi → aşılamaz |
| `SM_BlockWall_400_Door` | 400 × 20 × 400, açıklık 150 × 300 | §2 kapı kuralı |
| `SM_BlockRamp_400` | 400 uzun, 200 yükselir → **26.6°** | 44° sınırının altında, rahat |
| `SM_BlockRamp_400_Steep` | 400 uzun, 350 yükselir → **41.2°** | Sınıra yakın, dikkatli kullan |
| `SM_BlockStair_400` | 400 uzun, basamak 35 cm | 45 cm sınırının altında |
| `SM_BlockPlatform_120` | 200 × 200 × 120 | Zıplanarak çıkılır (≤127) |
| `SM_BlockPlatform_180` | 200 × 200 × 180 | Çıkılamaz — kesin engel |
| `SM_BlockCover_100` | 200 × 60 × 100 | Siper, üstüne çıkılabilir |
| `SM_BlockPillar_600` | 100 × 100 × 600 | Dikey vurgu (art bible §3) |

Hepsi tek materyal slotu, gri `MI_` (blockout'ta renk kararı verilmez).
Pivot köşede, 100 cm katlarında, 10 cm grid'e snap'li.

> **128–175 cm aralığında hiçbir parça yok** — bilinçli. §2'deki belirsiz bölge.

---

## 7. Kabul kriterleri

Her parça/prop için:

- [ ] Blender'da Unit Scale 0.01, ölçüler §2 tablosuna uyuyor
- [ ] Transformlar uygulanmış (Rotation 0, Scale 1), normaller doğru
- [ ] Pivot doğru yerde (modüler → köşe, tek prop → taban ortası)
- [ ] `UCX_`/`UBX_` collision FBX içinde, Auto Generate Collision kapalı import
- [ ] Adlandırma art bible §8'e uygun, kendi klasöründe
- [ ] Üçgen ve doku bütçesi §5 tablosunda
- [ ] Emissive 0, albedo sRGB 30–240
- [ ] Gri tonda ve 1/4 çözünürlükte siluetten tanınıyor (art bible §1 İlke 3)

Seviyeye yerleştirildikten sonra:

- [ ] Oyuncu 128–175 cm'lik hiçbir yüzeye "çıkabilirmiş gibi" bakmıyor
- [ ] Dövüş alanında her 10×10 m'de 2–4 tutulabilir nesne var
- [ ] Bir nesne 10x büyütüldüğünde tavana/geometriye girmiyor
- [ ] Oyuncunun sıkışabileceği çıkmaz köşe yok, her alanda ≥2 çıkış
- [ ] **Standalone'da** oynanıp ekran görüntüsü `production/qa/evidence/` altında
      (PIE değil — Escape PIE'yi kapatıyor)

---

## 8. Açık kararlar — kullanıcıya sor, kendin karar verme

1. **Blender kaynak dosyaları nereye?** `Tools/Blender/` önerim ama `Content/`
   altındaki kaynaklar auto-reimport'a takılıyor. Karar kullanıcının.
2. **Gerçekçilik düzeyi.** Art bible §6 açık bırakmış: (a) Megascans'ı baz al,
   proplarları sertleştir, ya da (b) her şeyi hafif stilize et. Art bible (a)
   öneriyor. Blockout kiti bu kararı etkilemez, propları etkiler.
3. **Nanite mi temizlik mi?** Art bible §6: statik dekor için Nanite + hafif
   decimate, tutulabilir/kahraman proplar için tam temizlik. Bütçe rakamları
   `/perf-profile` sonrası onaylanacak.
4. **Blockout kiti ne kadar kalıcı?** Jam finali hedefi varsa blockout'un bir
   kısmı final olarak kalabilir; o zaman gri `MI_` yerine palete çekilmiş
   materyal gerekir.

---

## 9. Sık yapılan hatalar — bu projeye özgü

| Hata | Sonuç |
|---|---|
| 128–175 cm platform | Oyuncu çıkamaz, seviyeyi suçlar |
| Dövüş alanına kapalı tavan | 10x ölçekleme fiziği patlar |
| Engebeli dövüş zemini | Fırlatılan nesne öngörülemez zıplar |
| Kılıç yoluna ince/delikli geometri | Kılıç takılır, geri dönmez |
| Smoothing = Off export | Unreal mesh'i fasetli import eder |
| Transform uygulanmadan export | Unreal'de yanlış ölçek/rotasyon |
| Prop başına yeni master material | Art bible §8 yasak; `MI_` kullan |
| Emissive ile "parlak" çevre | Art bible §1 İlke 2 ihlali; Lumen'de güvenilmez |
| `PlayerStart` üzerine trigger | Tutorial ilk adımı atlanır (GDD §3) |
| `Content/` altında kaynak `.fbx` silmek | Auto-reimport asset'i siler (CLAUDE.md) |
