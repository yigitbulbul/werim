# Günlük ilerleme

## 2026-12-29
- Son logdan beri koddaki çalışmaların büyük bölümü ve rapor bitti.
- Bugün modelleri bütün senelerle eğitmek yerine sadece önceki senelerle eğittiğim yeni kodlar yazdım. Çünkü modellerin ilerideki seneleri de görüp onların verilerinden yararlanması gerçekçi değil, gerçek hayatta ileriki seneleri göremez. Aynı zamanda yıl aralığını bu test için 2019-2025 yaptık, çünkü 2018'i de alsaydık iki çıtanın birbirinden farkı olmazdı, ayrıca Model 2'de ilçenin kendi ortalamasından farkı 0 olurdu.
- Yeni sonuçlarda Model 2 35,69 ortalama hata ile tahmin yaparken, önceki yılla aynı çıtası 38,21 ortalama hata yaptı. Modelin en kötü sonuç aldığı yıl hala 2023.

## 2026-12-17
- Model 2 script tahminleri `results/` klasörüne kaydedildi. Model 2'nin hatası değişmedi, yıl yıl modelin en çok hata yaptığı yıllar 2023'te yüksek tahmin etti (53,7 kg/da) ve 2020'de düşük tahmin etti (50,4 kg/da). En iyi tahminler 2021 (16,4 kg/da) ve 2017 (20,8 kg/da).
- 2020'deki düşük tahminde NDVI değerinin düşük fakat verimin yüksek olduğunu görüyoruz, tahmin olarak bu bitkilerin o yıl erken geliştiğini ve uydunun tam olgunlaşma sürecindeki yeşili algılayamamış olabileceğini söyleyebiliriz. 2023'te ise NDVI yüksek ama verim düşük, örneğin NDVI değeri 2024'ten yüksek ama verimi 2024'ten düşük. Bunun sebebi ağustosta sıcaklığa veya kuraklığa maruz kalmış olabilir.
- Model 1 script tahminleri de kaydedildi, model 1 de en çok 2020 ve 2023'te yanıldı. Yani sorun o yıllardaki temmuz yeşilliğinde, modellerde değil.

## 2026-12-13
- `model1_ndvi_line.py` oluşturuldu, yani model 1 yapıldı. Model 1 yılın uydu görüntülerini kenara koyuyor ve kalan 8 yılın uydu görüntüleriyle eğitip onu test ediyor.
- Model geçmeye çalıştığımız "Geçen Yılla Aynı" baselineını küçük bir farkla geçti, baseline 2018-2025 için 36,14 kg/da çıkmıştı, modelin sonucu ise 34,90 çıktı. Bu en basit model, yani en basit yöntemle geçilmesi en zor olan baselineı geçebiliyoruz. Fakat fark sadece 1,24 kg/da, yani geçti ama kesin de değil.
- `model2_ndvi_line.py` oluşturuldu, model 1 bütün ilçelere tek bir doğru çiziyordu, model 2 ise her ilçenin kendi ortalamasını çıkarıyor. Ortalamalar sadece eğitim yıllarından geliyor, test yılı karışmıyor. Model 2 2018-2025 için 32,20 çıktı, yani model 1'de 1,24 olan farkı 3,94 kg/da kadar açmış oldu. İlçe farkı çıkarılınca uydunun sinyali daha işe yarar oldu, model 1'e göre daha net, ama yine sadece 9 yıl var, kesin değil.
- Öğrenilen: `NumPy` sayılarla hızlı hesap yapan bir kütüphane, `np.polyfit(x, y, 1)` noktalara en uygun düz doğruyu bulur, `Anomaly` değer eksi o ilçenin ortalaması.

## 2026-12-09
- Bugün küçük ilçe kuralına karar verdik ve az hasat alanına sahip ilçeleri de tutmaya karar verdik. Çünkü az hasat alanına sahip ilçelerdeki alan sonucu bozabilecek kadar küçük değil. Ayrıca aralarında büyük bir sıçrama da olmaması bir sınır belirleyip onun altındakini almamayı zor hale getiriyor. Örneğin Kofçaz 10000 dekar hasat edilen alana sahip fakat bu bile birkaç yüz tarla ediyor. Bu kararı modelle test yapılmadan önce verdik.
- İlk baselineımız olan "Geçen Yılla Aynı" baselineındaki ortalama hata 36,14 kg/da çıktı. Ortalama verim yaklaşık 209, yani yaklaşık %17. İkinci baseline olan "İlçe Ortalaması" baselineındaki ortalama hata 54,55 kg/da çıktı (2018-2025), 9 yılın hepsinde 52,56. Geçen yılla aynı baseline tahmini daha iyi çıktı, iki olası nedeni eğilim ya da komşu yılların benzerliği, daha kontrol edilmedi.
- Baselineın ölçeceği yıllar 2018-2025, 2017 yok çünkü 2016'nın verim bilgisi yok, bu yüzden önceki yılla karşılaştıramayacağımız için 2017 dışarıda kalıyor, fakat model gene de 2017 yılını tahmin edebilir.
- Her tahmin için Hata = |gerçek - tahmin| yapıyoruz. Sonrasında da bütün hataların ortalamasını alırız ve birimi de kg/da olur ve kolay okunabilir.
- Öğrenilen: Modelimize geçmişteki verileri öğretip, sonrasında görmediği bir veriyle onu test edeceğiz. Elimizde 9 yıl var, şu şekilde yapıcaz: 2018'i kenara koy, kalan 8 yılla eğit, 2018le test et. Aynı yılda bütün ilçeler aynı havayı yaşar, 2020 iyi geçtiyse hepsi için iyi geçmiştir, rastgele bölersek 2020'deki bazı ilçeler eğitime düşer ve model 2020'nin iyi geçtiğini öğrenir, yıl yıl ayırmak bu ihtimali ortadan kaldırır. `shift` aracı bir sütunu bir satır aşağı kaydırır, böylece her satır bir önceki satırın değerini görür. `groupby("sütun")` aracı satırları o sütundaki değerlere göre gruplara ayırır ve her gruba ayrı hesap yapar. `extend` aracını `extends` diye yazdım ve doğrusunu artık biliyorum. Listeye yılların karışmasını engelledim, karışsaydı kod hala çalışırdı ama yanlış olurdu.
- Her yılın ortalama verimine baktık ve fark ettik ki 2017-2021 arası 238-265 kg/da verim alarak gayet istikrarlı ve yüksek giderken 2022'de 208, 2023'te 138, 2024'te 171, 2025'te 122 kg/da çıktı. Son yıllarda sert bir düşüş var, ilçe ortalaması baselineının daha fazla hata oranının olmasının sebebi bu, çünkü geçen yıl baselineı bu düşüşü takip ediyor. Düşüşün nedeni hakkında araştırma yapılacak.

## 2026-12-06
- code: Her ilçenin TUIK tarafından tanımlanan kodu.
- year: Verinin alındığı yıl.
- province: İl.
- district: İlçe.
- ndvi_july: Temmuzdaki ilçelerdeki sadece tarlaların yeşillik değeri, 0 ve 1 arasında bir değer alır, su ve bulut gibi durumlarda ise -1'e kadar değer alabilir.
- n_days_july: Temmuz ayında uydudan gelen toplam gün sayısı, bulutlu günler de dahil.
- mean_clear: Bir tarlanın kaç kez temiz görüldüğünün ortalaması.
- no_clear: Tarlaların ne kadarının temmuzda görülemediği.
- sown_area_da: Ekilen alan miktarı, dekar cinsinden.
- harvested_area_da: Biçilen alan miktarı, dekar cinsinden.
- yield_kg_da: Dekar başına kaç kilo verim geldiğinin değeri (üretim x 1000 / hasat edilen alan).
- production_t: Toplam üretim, ton cinsinden.

## 2026-12-02
- `ndvi_one.py` dosyasına gün sayısı ve 2 bulut ölçüsü eklemiştik, bunların NDVI değerlerinde bir değişime neden olup olmadığını test etmek için `ndvi_july.csv` ve `ndvi_tekirdag.csv` dosyalarını `code` ve `year` üzerinden `merge` ile birleştirdim. Sonuç olarak 99 satır eşleşti ve çıkan en büyük fark 1.67e-16 yani pratikte 0, bu bilgisayarın yuvarlama farkı. Değer değişmedi çünkü NDVI'yı hesaplayan satıra dokunmadık.
- Edirne kararı `DECISIONS.md` dosyasına yazıldı.
- `create_table.py` dosyası üzerinden `NDVI` ve `TUIK` verimini `code`, `year`, `province` ve `district` üzerinden birleştirdik. Sonuç olarak `table.csv` dosyası 162 satır, 12 sütun olarak oluştu. Githubda da görünmesi için data klasörüne kaydedildi.
- `plot_ndvi_vs_yield.py` dosyasında x eksenine `Temmuz NDVI`, y eksenine `Verim` koyularak bir grafik oluşturacak kod yazıldı. Grafikte pozitif bir ilişki var, NDVI yüksek olan ilçelerde genelde verim de yüksek. Tahmin olarak yükselen bir ilişki olacağını düşünmüştüm, ve bu tahmin tuttu. Dağılma geniş, NDVI ≈ 0.38 ölçüldüğü yerlerde verim 160 ve 325 arası değişiyor.
- `sort_biggest_yield.py` dosyası ile en yüksek verime sahip olan ilçelere bakıldı. Üçü de Kırklareli'den çıktı, bunun yıl etkisi olabileceğini düşünüyoruz. En yükseği ise 2020'de Pınarhisar çıktı, 372 kg/da.
- Öğrenilen: `matplotlib`, `merge`, `sort_values`

## 2026-11-26
- `src/clean_tuik.py` tamamlandı (Yiğit yazdı): 4 blok `read_block(start_row, value_name)` fonksiyonuyla okunuyor, `melt` ile uzun formata çevriliyor, ilçe adı regex ile il/ilçe/kod olarak ayrılıyor, 4 tablo `merge` ile birleşiyor.
- Çıktı: `data/processed/tuik_yield.csv`, 243 satır (27 ilçe × 9 yıl), 8 sütun. Git'te yok; kod tekrar çalıştırılarak üretilir.
- Sağlama: verim = üretim × 1000 / hasat alanı. En büyük fark 0.49997 kg/da (TÜİK'in tam sayıya yuvarlaması). Yiğit farkın 0.5'in altında kalacağını doğru tahmin etti.
- Öğrenilen: Python kodu yukarıdan aşağıya çalışır (NameError iki kez); `yield` ayrılmış kelime; geçen test her zaman doğru kod demek değil (parametreleri kullanmayan fonksiyon testi geçiyordu).
- İlçe sınırı kaynağı seçildi: geoBoundaries v6 (GAUL 2015'te Ergene, Kapaklı, Süleymanpaşa yok). Bkz. DECISIONS.md.
- `src/check_boundaries.py` (Yiğit): Trakya dikdörtgenindeki ilçeler 39 çıktı; 11'i başka illerden (İstanbul, Çanakkale, Balıkesir, Bursa). Dikdörtgen yetmez, ilçeler açıkça seçilmeli.
- geoBoundaries'te ş, ı, ğ, İ, Ş harfleri `?` olmuş (ç, ö, ü sağlam; muhtemelen Latin-1 kodlaması, doğrulanmadı). `src/match_districts.py` (Yiğit): `to_gb_name()` TÜİK adını bu bozuk biçime çeviriyor; 3 örnekte doğru.
- Akşam: 27 ilçenin 27'si geoBoundaries'te bulundu (bulunamayan 0), `data/district_mapping.csv` kodla üretildi ve repoya eklendi.
- İlk NDVI (`src/ndvi_one.py`, Yiğit): Çorlu, Temmuz 2023, 7 Sentinel-2 görüntüsü (tek kare 35TNF, 5 günde bir). Bulut maskesi (SCL 3, 8, 9, 10) ve medyan sonrası NDVI: tüm ilçe 0.315, WorldCover tarım alanı 0.289, orman 0.663. Maske ortalamayı düşürdü çünkü Temmuz'da yeşil olan orman/çayır çıktı, geriye büyük kısmı hasat edilmiş tarım alanı kaldı (orman testiyle doğrulandı).
- 2017–2018 L2A kontrolü (Çorlu, Temmuz): 2017'de 3, 2018'de 6, 2023'te 7 görüntü. Veri var ama 2017 seyrek; her ilçe-yıl için görüntü sayısı kaydedilecek, 2017 için L1C ya da 8 yıl seçeneği veriye göre kararlaştırılacak.
- Gözlem: tarım alanı ortalama NDVI'ı hem ayçiçeği payını hem sağlığını taşıyor; ileride yeşil piksel eşiği ve TÜİK ekim alanıyla karşılaştırma denenecek.
- Rapor taslağı son tarihi 20 Aralık (TÜBİTAK proje hocası, Turnitin). Bkz. PLAN.md.

## 2026-11-20
- 19 Kasım çalışılamadı (baş ağrısı); program iki gün geride.
- `python-calamine` requirements.txt'e eklendi ve kuruldu (önce dosya kaydedilmediği için kurulmamıştı).
- `src/clean_tuik.py`: TÜİK dosyası pandas ile ham haliyle okundu (40 × 30). Yapı çözüldü: 4 ölçüm bloğu alt alta, yıl sütunu, ilçe adları `İl(İlçe)-kod` biçiminde.
- Bulgu: 28 ilçe seçildi, dosyada 27 var. Eksik: Kırklareli Demirköy (Bulgaristan sınırı, orman). Neden doğrulanmadı.
- Öğrenilen: `import pandas as pd`; göreli dosya yolu terminalin bulunduğu klasöre göredir; sayıya bakmadan önce etiketine ve birimine bak.

## 2026-11-18
- VS Code'da venv kuruldu, paketler yüklendi (earthengine-api 1.7.53, pandas 3.1.1).
- İki kurulum hatası çözüldü: cryptography 49+ Intel Mac paketi yok, `cryptography<49` sabitlendi (bkz. DECISIONS.md); python.org Python'unun SSL sertifikaları `Install Certificates.command` ile kuruldu.
- `earthengine authenticate` yapıldı. Token repo dışında (`~/.config/earthengine/`).
- İlk araştırma kodu: `src/check_ee.py` (Yiğit yazdı). Tekirdağ (27.51, 40.98) üzerinden Temmuz 2025'teki ilk Sentinel-2 görüntüsünün tarihi: 2025-07-02.
- Öğrenilen: Earth Engine'de kod bir tarif oluşturur, hesap `getInfo()` ile Google sunucusunda yapılır; büyük görüntüler indirilmez.

## 2026-11-15
- Profil: Python temel sözdizimine aşina (Java sayesinde), git push/pull mantığını biliyor, Earth Engine hesabı yok.
- Salıya (17 Kasım) kadar az zaman var.
- Repo kuruldu: klasörler, README, .gitignore, requirements.txt, CLAUDE.md, docs.
- Earth Engine hesabı açıldı ve noncommercial kayıt tamamlandı (proje `werim-514813`, Community tier).
- Mac Intel çıktı; Homebrew yerine Python python.org'dan kurulacak.

## 2026-11-13
- Proje talimatı hazırlandı.
- Tasarım ilhamı için OneSoil, TEMA ve Doktar siteleri incelendi; logo eskizleri çıkarıldı.
