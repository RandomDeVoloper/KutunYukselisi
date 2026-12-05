# Tutorial hareket görüntüleri

## İlk örnek: telekineziyle tut ve bırak

`Stand_Arena` ders sırasındaki ilk telekinezi hareketi için 3–5 saniyelik sessiz, döngüye uygun bir çekim hazırlanacak. Tek nesne kadrajın ortasına yakın olacak. Oyuncu nesneyi hedefleyip sol fareyi basılı tutacak, nesneyi belirgin biçimde kaldıracak ve tuşu bırakarak serbest bırakacak. Son kare, ilk kareye yakın bir duruma dönecek; gerekirse araya kısa bir bekleme konacak.

## Üretim sırası

1. PIE veya bağımsız oyun penceresini 16:9 çözünürlükte aç. Windows Game Bar/OBS ile yalnızca oyun görüntüsünü, mümkünse 1080p ve 30/60 FPS olarak kaydet. Her hareket için eylemden önce ve sonra yaklaşık birer saniye boşluk bırak. Kayıtları `Saved/TutorialCapture/Raw/` altına koy.
2. İlk ham kayıttan başlangıç ve süreyi seç. `Tools/TutorialGIF/Convert-TutorialClip.ps1` ile aynı kesitin 480 piksel genişliğinde, 12 FPS döngüsel GIF önizlemesini ve 24 FPS H.264 MP4 sürümünü üret. Çıktılar varsayılan olarak `Saved/TutorialCapture/Output/` klasörüne yazılır.
3. Önizlemede hareket tek bakışta anlaşılmıyorsa kadrajı veya kesiti düzelt. Gerekiyorsa eylem tuşunu videoya küçük bir işaret olarak ekle; uzun metni videoya gömme.
4. Onaylanan MP4 dosyasını `Content/Movies/Tutorial/` altına taşı. Unreal içinde File Media Source, Media Player ve Media Texture oluştur; öğretici widget’ındaki Image alanına bağla. İlgili ders açıldığında videoyu başlat, ders kapanınca durdur. GIF dosyası inceleme ve paylaşım için kalır.
5. PIE’de ilk dersin doğru klibi açtığını, tekrarladığını, ders bitince durduğunu ve paketlenmiş oyunda dosyanın bulunduğunu doğrula. Sonra aynı yöntemi diğer derslere uygula.

Örnek dönüştürme komutu:

```powershell
powershell.exe -ExecutionPolicy Bypass -File Tools/TutorialGIF/Convert-TutorialClip.ps1 -InputPath 'Saved/TutorialCapture/Raw/telekinezi_kayit.mp4' -Name 'telekinezi_tut_birak' -StartSeconds 2 -DurationSeconds 4
```

## Çekim listesi

Mevcut dokuz dersin sırası: zıpla, tut/bırak, boyut değiştir, havada sabitle, köprü parçasını sabitle, kılıca bin, kılıcı kontrol et, nesne fırlat/ez, son kılıca bin. İlk klip kabul edildikten sonra aynı hareketi tekrar kullanan derslerde aynı klip mi yoksa farklı kadraj mı gerektiğine karar verilecek.

Oyunda GIF dosyasını doğrudan oynatmak yerine MP4 sürümünü Media Framework üzerinden göstermek seçildi; Epic, UMG içinde Media Texture kullanımını belgeliyor ve uyumluluk için H.264 MP4 öneriyor. GIF çıktısı üretim önizlemesi olarak korunacak.
