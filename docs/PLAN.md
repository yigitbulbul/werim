# Program (TÜBİTAK 2204-A)

Son başvuru: 4 Ocak 2027, 17:30. İç hedef: 2 Ocak'ta gönderilmiş olması.

Hedef sonuç ("vay" grafiği, karar 2026-11-18): Kurak bir yılda ilçe ortalaması verimi fazla tahmin ederken Werim'in düşüşü Haziran sonundan yakaladığını gösteren grafik. Kurak yıl(lar) varsayılmaz, veriden (ERA5 yağışı ve TÜİK verimi) belirlenir. Grafik bunu göstermezse, göstermediği dürüstçe raporlanır.

## Tatil sonu (18–22 Kasım): Tekirdağ
| Gün | İş | Bitti sayılır |
|---|---|---|
| Çar 18 | TÜİK dosyasını pandas ile aç ve temizle | `data/processed/tuik_yield.csv`, 28 ilçe × 9 yıl |
| Per 19 | İlçe sınırı verisini seç ve Earth Engine'e yükle | 28 ilçe eşleşiyor (Ergene ve Kapaklı dahil) |
| Cum 20 | Bulut ve tarım alanı maskesi. Kontrol: 2017–2018 için S2 L2A var mı? | Bir ilçe, bir yıl için Temmuz NDVI'ı |
| Cmt 21 – Paz 22 | 11 ilçe × 9 yıl NDVI | Tekirdağ NDVI tablosu |
| Paz 22 (son iş) | İlk bakış: Tekirdağ Temmuz NDVI ve verim saçılım grafiği (99 nokta). Sonuç değil, yön kontrolü. | Grafik `notebooks/` içinde |

## Okul dönemi 1 (23 Kasım – 6 Aralık): Tek tablo
- 23–29 Kasım: Kırklareli NDVI (8 ilçe); ERA5-Land Nisan–Temmuz yağış ve sıcaklık.
- 30 Kasım – 6 Aralık: `data/processed/dataset.csv` (ilçe-yıl satırları). Edirne ayrı işaretli. Kurak yıl adaylarını veriden belirle.
- 6 Aralık civarı: ARBİS kaydının tamamlandığını kontrol et.

## Okul dönemi 2 (7–20 Aralık): Model ve rapor birlikte
Değişiklik (2026-11-26): TÜBİTAK proje hocası raporu Turnitin'den geçirmek için en geç **20 Aralık**'ta istiyor. Rapor artık modelle paralel yazılıyor. Raporu Yiğit yazar, Claude geri bildirim verir (Turnitin yapay zekâ metnini de işaretleyebilir).
- 7–13 Aralık:
  - Model: baseline'lar (önceki yıl, ilçe ortalaması), doğrusal regresyon, leave-one-year-out, MAE ve MAPE.
  - Rapor: Giriş, Veri ve Yöntem bölümleri (sonuca bağlı değil).
- 14–19 Aralık:
  - 3 grafik:
    1. Tahmin ve gerçek verim
    2. Yıl yıl hata: model ve iki baseline
    3. Kuraklık yılı: ilçe ortalaması tahmini, Werim tahmini ve gerçek verim ("vay" grafiği)
  - Rapor: Sonuçlar, Tartışma, Sınırlılıklar.
  - Random forest yalnızca zaman kalırsa.
- **20 Aralık: Tam taslak hocada.**

## Rapor sonrası (21 Aralık – 2 Ocak)
- 21–27 Aralık: Hocanın okuması ve Turnitin kontrolü. Bu sırada küçük düzeltmeler.
- 28 Aralık – 1 Ocak: Hocanın notlarına göre düzeltmeler.
- 2 Ocak: Gönderim
- 3–4 Ocak: Tampon

## Sıkışırsa kesilecekler (sırayla)
1. Sentinel-1 radar doğrulaması (zaten ek iş)
2. Random forest
3. Edirne (Tekirdağ + Kırklareli yeterli)

## TÜBİTAK proje hocasından ricalar (yurt dışı danışmanının önerisi, 2026-11-18)
- [x] ARBİS kaydı: hocanın kaydı zaten var (2026-11-19). Başvuruda danışman bilgilerini Yiğit girecek.
- [ ] Göndermeden önce raporu TÜBİTAK kuralları ve formatı açısından okusun ve Turnitin'den geçirsin. Taslak en geç 20 Aralık'ta hocada.
- [ ] Bölge sergisine çağrılırsak okul işlemlerinde ve sergide destek.
- Kategori ve rapor kuralları: TÜBİTAK 2204-A çağrı metninden Yiğit ve Claude birlikte okuyacak.
- Hocanın kişisel bilgileri (ARBİS, kimlik vb.) repoya ve sohbete girmez.

## Açık noktalar
- Yiğit'in Aralık sınav haftası? Öğrenince yük kaydırılacak.
- ÇÖZÜLDÜ (2026-11-26): Haziran sonu ve Temmuz sonu tahminleri karşılaştırılacak (bkz. DECISIONS.md). Babadan sorulacak: Trakya'da ayçiçeği çiçeklenme ve hasat ayı.
- Ek iş adayı: Sentinel-1 ile ayçiçeği doğrulaması (Qadir vd.), tek ilçe-tek yıl. Ana doğrulama: Temmuz yeşil tarım alanı ile TÜİK ekim alanı karşılaştırması (NDVI'dan hemen sonra).
