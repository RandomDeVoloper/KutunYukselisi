# Toygard: Çekim Günü

Mağaza sayfası için oyundaki kontroller ve bütün çekimler, haritadaki sırayla. Karelerin görevi ve kuralları [STORE.md](STORE.md) içinde.

Kısaltmalar: **EG** ekran görüntüsü, **GIF** mağaza GIF'i, **F** fragman sahnesi.

## 1. Hazırlık

- [ ] Çekilecek sürüm belli. Mümkünse paketlenmiş oyun, değilse Standalone.
- [ ] Ekran 1920 x 1080, tam ekran, 60 FPS. Ekranda hata ayıklama yazısı yok.
- [ ] Hareket bulanıklığı kapalı ya da en düşük.
- [ ] Kayıt programı 1080p, 60 FPS, yüksek kalitede. 10 saniyelik deneme kaydı izlendi.
- [ ] Oyun sesi ayrı kanalda ya da müzik kapalı. Müzik kurguda eklenecek.
- [ ] Bildirimler kapalı, diskte yer var.
- [ ] Kontrol listesi `H` ile gizli.

## 2. Önce kontroller

Çekimden önce bir kez baştan sona oyna. Bir madde tutmazsa sağdaki değişikliği yapmadan o sahneyi çekme.

| Kontrol | Tutmazsa |
|---|---|
| [ ] Kamera 1. şahıs | `First-Person` etiketi `Third Person` olur, capsule'daki el buna göre çizilir |
| [ ] Ezilen asker küçülerek yok oluyor | Capsule fikri, EG 2 ve fragman açılışı yeniden düşünülür |
| [ ] Parça uzuyor ve köprüden geçiliyor | EG 1, GIF 1 ve kısa açıklama değişir |
| [ ] Sandık havada sabit kalıyor, üstüne çıkılıyor | EG 4, GIF 2 ve kısa açıklama değişir |
| [ ] Balta fırlıyor ve ele geri dönüyor | EG 5, EG 6 ve özellik listesi değişir |
| [ ] Kılıç zihinle yönetiliyor ve büyüyor | GIF 3 ve uzun açıklama değişir |
| [ ] Uçan kılıç düzgün çalışıyor | Özellikten çıkar, fragmanda yerine dev kaya gelir |
| [ ] Uzuv kopması sürümde var | Yoksa `Gore` etiketi çıkar |
| [ ] 50 asker ve süre sayacı duruyor | Özellik listesindeki madde değişir |
| [ ] Toy gecesi sürümde var | Yoksa uzun açıklamanın hikâye bölümü kısalır |

## 3. Çekim sırası

Her sahnede önce videoyu al, sonra aynı anı ekran görüntüsü için tekrarla. Videolarda başta ve sonda 1 saniye boşluk bırak. EG için 5–10 deneme al.

| Sıra | Yer | Çekilecek | Video | EG | Kullanım |
|---|---|---|---|---|---|
| 1 | Kızıl mağara | İki sandığı havada sabitle, üstüne zıpla | [ ] | [ ] | EG 4, GIF 2, F 0:07 |
| 2 | Mağara çıkışı | Parçayı tut, uçurumun üstünde uzat; karşıda kırmızı köprü | [ ] | [ ] | EG 1, GIF 1, F 0:02 |
| 3 | Mağara çıkışı | Uzayan parçanın üstünden koş | [ ] | | F 0:05 |
| 4 | Balta alanı | Baltayı hedef kuklasına fırlat, mor ağaçlar arkada | [ ] | [ ] | EG 5 |
| 5 | Balta alanı ya da arena | Uçan kılıçla geçiş | [ ] | [ ] | Yedek EG, F 0:24 |
| 6 | Arena, heykel yönü | Heykel ay ışığında, önde büyütülmüş kaya | [ ] | [ ] | EG 7, F 0:21 |
| 7 | Arena, heykel yönü | 4–6 asker koşarken önde tutulan nesne | [ ] | [ ] | EG 3, F 0:13 |
| 8 | Arena, mor ağaçlar | Koşan askeri havada yakala, küçült, yok et | [ ] | [ ] | EG 2, F 0:00 |
| 9 | Arena, meşaleler | Baltayı askere sapla, geri çağır; diğerleri yaklaşıyor | [ ] | [ ] | EG 6, F 0:10 |
| 10 | Arena | Kılıcı zihinle yönet, büyüt, kalabalıktan geçir | [ ] | | GIF 3, F 0:17 |
| 11 | Arena | Son askeri ez, sonra 3 saniye hareketsiz kal | [ ] | | F 0:35 |
| 12 | Her yer | Hızlı kesme için 10 kısa an: büyütme, ezme, balta, kılıç, kaçış | [ ] | | F 0:27 |

En önemli üç sahne 8, 2 ve 10. Zaman daralırsa önce bunları bitir.

## 4. Sahnede dikkat

- **Dayanıklılık:** Tutma yaklaşık 8 saniye sürüyor. Çubuk dolmadan yeni denemeye başlama.
- **Arena süresi:** 5 dakika. Heykeli savaş başlamadan ya da az asker varken çek.
- **Köprü parçası:** Yeterince büyütülmezse yerine dönüyor.
- **Öğretici paneli:** En fazla bir karede görünebilir. Panel kaybolmadan EG alma.
- **Her yaşa uygun kareler:** EG 1, 4, 5, 7 ve yedekte asker, kan ya da ezme görünmesin.
- **Uzuv kopması:** Fragman sahnelerinde olmasın. Olursa sahneyi tekrar çek.
- **Mavi kartal:** Kadraja girmesin.
- **Kamera:** Yavaş çevir. EG alırken sabit tut.

## 5. Günü kapatmadan

- [ ] Her video baştan sona izlendi: takılma, bildirim ve hata yazısı yok.
- [ ] EG 1–7 var, en az 1920 x 1080.
- [ ] EG 2, 3 ve 6 yan yana konunca farklı yerler gibi görünüyor.
- [ ] Parlayan nesnenin rengi bir EG'den alındı, capsule brifine yazılacak.
- [ ] Capsule çizeri için toplandı: el ve kol, asker, ay, menüdeki Toygard modeli.
- [ ] Dosyalar sahne numarasıyla adlandırıldı (`08_asker_ezme_v3.mp4`) ve yedeklendi.
- [ ] Kontrollerde tutmayan maddeler STORE.md için not edildi.
