# Erlik, Görev 1: yol ve düşen kaya (2026-12-23)

## Heykele yürüyüş: GEÇTİ

`Stand_Arena1`, PIE, gerçek oyuncu karakteri (`BP_Telekinezi_C_1`). Klavye yerine karakterin yürüme hızı betikle verildi (en çok 700; oyunun yürüme hızı 725); çarpışma, eğim ve basamak kuralları oyununkidir. Takıldığı yerde zıplama hızı (575) verildi.

Arena kenarından heykel platformuna batı yolundan çıkıldı. Görünmez duvar durdurmadı. Yol pürüzlü: 45 birimlik basamak sınırını aşan kayalar yüzünden 10 kadar yerde zıplamak gerekti (ilk basamak yaklaşık 65 birim, y 9600). Sondaki dik bölüm x 32000-32900, y 14900-15700.

Kartal durakları (`Perch`) için noktalar: (28750,10000,1835), (29300,11700,2540), (29600,13000,2950), (30200,14000,3450), (31000,14800,3850), (32300,15100,4720), (33000,16000,5447), (33200,17000,5332), (34500,18900,5500), (37000,18500,5510).
`TouchPoint` önerisi: (37000,18500,5615) çevresi; heykele tam uzaklık Görev 6'da ayarlanacak.

Diğer iki yol yürünmedi. Görüntü `erlik-yol-genel.png` yolun genel halidir, yürüyüş anı değildir.

## Düşen kayayı yakalama: DENENMEDİ

Basılı fare tuşu betikle verilemediği için elle denenmesi gerekiyor. Karar: Görev 7'de, sınav kurulunca elle 5 deneme yapılır; 3'ü başarılmazsa `FallSpeed` düşürülür. Yanlış çıkarsa bedeli yalnızca bu değerin değişmesidir. Sabitlenen kalasın üstünde durulabildiği 2026-12-17'de köprü dersinde denenmişti.

## Yol düzleme: GEÇTİ (2026-12-23)

Kullanıcı kararıyla `4_TanriAlani/Gameplay/YolRampalari` klasörüne 23 görünmez rampa (`ErlikRamp_*`, `InvisibleWall`, oyunda gizli) kondu. Aynı yöntemle yeniden yürütüldü: arena kenarından platforma 0 zıplama, yaklaşık 22 sn. En dik rampa 39 derece. Hat x 33200-34600 arasında (33100,17900), (33300,18800), (34600,19000) noktalarından geçmeli; doğrudan gidilirse boşluğun köşesi kesilir.
