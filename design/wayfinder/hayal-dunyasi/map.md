# Hayal dünyası — karar haritası

Label: wayfinder:map

## Destination

50 düşman sonrası Erlik görevi ve hayal dünyasının onaylanmış tasarım belgesi: hikaye, sınavlar, mekan, geçişler ve ilk oynanır parçanın kapsamı. Belge bitince geriye karar kalmaz, yapım başlar.

## Notes

- Takip: yerel markdown. Kartlar `issues/` altında; `Status: open | claimed | resolved`, `Blocked by:` satırı engelleri gösterir. `.scratch/` git'te yok sayıldığı için harita burada duruyor.
- Her oturumda: `grilling`, `domain-modeling`; sınav ve mekan kartlarında ayrıca `level-design`.
- Renk kuralı (`design/art/art-bible.md`): altın yalnızca oyuncunun gücüne ait, Gök Mavisi ilahi mekana.
- Mevcut durum, 2026-12-23'te okundu:
  - `BP_StandGameMode.AddKill` 50'de `Oba_L`'yi açıyor (neredeyse boş harita). `WBP_StandHUD` da 50'de yükleme ekranı gösterip 5 sn sonra `L_Trailer`'ı açmaya çalışıyor. İkisi çakışıyor.
  - `Oba_L`, `MapsToCook` listesinde yok. Paketlenmiş oyunda açılmayabilir (denenmedi).
  - Mağara dersleri tutma, ölçekleme, eksen kapatma ve sabitlemeyi zaten öğretiyor.
  - Ölçekleme eksen başına en fazla 10. Üst sınır `BP_Telekinezi.UpdateObjectScale` içinde sabit sayı; alt sınır değişken (`ScaleMinAxis`).
  - `BP_Soul` hazır: yaklaşınca oyuncunun eline çekiliyor ve XP veriyor; `BP_Enemy` ona bağlı. Heykele uçmuyor.
  - Asıl seviye `Stand_Arena1`; Sanctuary taslağı kullanılmayacak (kullanıcı, 2026-12-23). Savaş alanından heykelin platformuna çıkan üç taş yol hazır.
  - Tanrı heykeli sabit model; tanrı için kayıtlı ses bulunamadı.

## Decisions so far

Harita çizilirken kullanıcının kabul ettiği temel kararlar (kartları yok):

- Tanrı intikam istiyor, oyuncuyu havarisi seçti; verdiği güç obje manipülasyonu (kullanıcının sözü).
- Stand_Arena, 50 düşman dahil, tutorialdır. 50. düşmandan sonra "Erlik'e git" görevi çıkar; asıl hikaye onun yanında başlar. Mağara dersleri kalır.
- Totemle kartala dönüşen Erlik, oyuncunun yol göstereni ve üstadıdır; savaşa da katılır.
- Tanrıyı diğer tanrılar taşa hapsetti; heykel onun hapishanesi, arenadaki düşmanlar o tanrıların askerleri.
- Önce tasarım belgesi, ardından tek sınavlık oynanır parça.

Kapanan kartlar:

- [Tanrı kim ve suçu neydi](issues/01-tanri-kim.md): Erlik; Ülgen'e başkaldırdığı için taşa hapsedildi, hikayeyi kendi tarafından anlatır.
- [Neden bizi seçti ve ne istiyor](issues/02-neden-biz.md): bizi ve obamızdaki toyu diğer tanrılar öldürdü, Erlik diriltti; ikimiz de onlardan intikam istiyoruz.
- [Hayal dünyası neyi yeni öğretiyor](issues/03-yeni-olan-ne.md): obje manipülasyonunun kendisi (tut, büyüt/küçült, sabitle); ayrı bir yetenek yok.
- [Sınavların sırası ve kuralları](issues/05-sinavlar.md): güç mağaradan beri var; toy gecesinde tut, büyüt/küçült, sabitle, hepsi. Oba kurtulmaz.
- [50. kill'den hayal dünyasına geçiş](issues/04-gecis-ani.md): 50 düşman, totem, kartala dönüşen Erlik, "Erlik'e git" görevi; heykele dokununca toy gecesi.
- [Mekan: hayal dünyası nerede geçiyor](issues/06-mekan.md): obamızın tanrılarca yok edildiği toy gecesi.
- [Uyanış: oyun nereye devam ediyor](issues/07-uyanis.md): heykelin önünde uyanır, yemin eder, "Ülgen'i bul" görevi çıkar ve sürüm biter.
- [Tanrının sesi ve görünüşü](issues/08-tanrinin-sesi.md): heykel kıpırdamayan bedeni, kartal ise konuşan, öğreten ve savaşan ruhu.
- [Kartal savaşta ne yapar](issues/10-kartal-savasta.md): emirle dalıp sersemletir, bitiren hamle oyuncunun; ilk kullanım heykel yolundaki pusu.
- [İlk oynanır parçanın kapsamı](issues/09-ilk-parca.md): totem, kartal, toy gecesinde Sabitle sınavı, yemin; 50. düşmandan ana menüye takılmadan.

## Not yet specified

- Oyunun geri kalan hikayesinin GDD'ye nasıl yansıyacağı.

Diğer açık noktalar tasarım belgesinde öneri olarak cevaplandı: [Erlik ve Toy Gecesi](../../gdd/erlik-toy-gecesi.md). Belge onaylandı (2026-12-23).

## Out of scope

- Mağara derslerini yeniden yapmak: 50 kill sonrası kararıyla kapsam dışı kaldı.
- Uyanıştan sonraki bölümün kendisini tasarlamak: burada yalnızca nereye çıkıldığı kararlaştırılır.
