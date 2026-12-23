# 50. kill'den hayal dünyasına geçiş

Type: wayfinder:grilling
Status: resolved
Blocked by: -

## Question

50. düşman düştüğü andan tanrının karşısında durduğu ana kadar oyuncu ne görür, ne duyar, kontrol ne zaman gider ve ne zaman geri gelir? Süre sayacı bu anda ne olur?

## Comments

Taslak (2026-12-23, Claude'un önerisi, onaylanmadı), yaklaşık 10 saniye:

- 0 sn: 50. düşman düşer, zaman yavaşlar, müzik kesilir. Süre sayacı durur ve kaybolur; HUD kapanır.
- 2 sn: Kontrol gider, oyuncu hasar almaz. Kalan düşmanlar donar. Yerden turkuaz ruhlar yükselip heykele akar.
- 5 sn: Kamera heykele döner. Taş boydan boya çatlar.
- 8 sn: Ses: "Uyan." Ekran kararır, yalnızca nefes duyulur. Harita bu karanlıkta değişir; yükleme ekranı gösterilmez.
- 10 sn: Oyuncu hayal dünyasında gözünü açar, kontrol hemen geri gelir. Erlik oyuncu yürürken konuşur.

Süre 50 kill'den önce biterse bugünkü TIME'S UP ekranı kalır, geçiş olmaz.

## Answer

Yukarıdaki yaklaşık 10 saniyelik sahne **kabul edildi**. (Kullanıcı kararı, 2026-12-23) Bugünkü iki çakışan geçişin (`AddKill` ve `WBP_StandHUD`) yerini alır.

**Yeniden açıldı** (kullanıcı, 2026-12-23): 50. düşmandan sonra oyuncu otomatik çekilmez. **"Erlik'e git" görevi çıkar**, oyuncu heykele kendisi yürür. Yukarıdaki 10 saniyelik sahne artık geçerli değil. Stand_Arena'nın tamamı, 50 düşman dahil, tutorial sayılır.

Öneri (onaylanmadı): 50. düşmanda sayaç durur, düşman gelmez, ruhlar heykele akar ve görev yazısı çıkar; kontrol oyuncuda kalır. Heykele dokununca "Uyan" ve kararma.

Denenmedi: savaş alanından heykelin platformuna oyunda yürünüp yürünemediği.

## Answer (geçerli olan)

50. düşmandan sonra **"Erlik'e git" görevi** çıkar; oyuncu heykele kendisi yürür. (Kullanıcı kararı, 2026-12-23)

Claude'un önerdiği, itiraz edilmeyen ayrıntılar: sayaç durur, yeni düşman gelmez, ruhlar heykele akar, kontrol oyuncuda kalır; heykele dokununca "Uyan", kararma ve toy gecesi. Yolun yürünebildiği yapım başında oyunda denenmeli.

Güncelleme (kullanıcı, 2026-12-23): 50. düşmandan sonra **totem** elde edilir, Erlik kartal olarak belirir ve yol gösterir.

Öneri (onaylanmadı): totemi alınca heykelin ışığı kartala dönüşüp yanına iner; "Erlik'e git" görevinde oyuncu kartalı izleyerek heykele yürür.
