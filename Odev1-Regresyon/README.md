# Ödev 1 · Sinir ağı ile regresyon

[Meta-parametre analizinin ayrı sunumu](../Meta-Parametre/)

[Eğitim kodu ve kayıtlı sonuçları içeren Jupyter Notebook](egitim.ipynb)

[Etkileşimli analiz defterini aç](analiz.ipynb)

[Python kodu](regresyon.py) · [Genel rapor (PDF)](rapor.pdf) · [Aktivasyon raporu (Word)](aktivasyon.docx) · [Sonuç tablosu (CSV)](aktivasyon.csv)

Ağ, −2 ile 2 arasındaki 21 noktadan **y = 1 + sin(πp/4)** fonksiyonunu öğrenir. Altı deneyde sırasıyla aktivasyon fonksiyonu, öğrenme oranı, optimizasyon algoritması, başlangıç ağırlıklarının dağılımı, gizli katman sayısı ve nöron sayısı değiştirilir.

## Aktivasyon karşılaştırması

Word raporunda yer alan yedi seçenek arasında **Tanh** en düşük ortalama karesel hatayı verdi. MSE 0,00010 ve R² 0,99980 olarak ölçüldü. ReLU ise 20,56 saniyeyle en kısa eğitim süresine sahipti.

[Şekil 1](grafikler/sekil1.png) · [Şekil 2](grafikler/sekil2.png) · [Şekil 3](grafikler/sekil3.png)

## Çalıştırma

Bu klasörde `python regresyon.py` komutunu çalıştırın. Program veriyi üretir, deney tablolarını terminale yazdırır ve her deneyde MSE değeri en düşük modelin grafiğini `grafikler/` klasörüne kaydeder. CSV ve üç şekil Word raporundan aktarılmıştır.


## Altı parametrenin yeniden denenmesi

[25 koşulun ölçümleri](deneyler.csv) 300 eğitim turundan sonra 21 eğitim noktası üzerinde hesaplandı. Aşağıdaki bağlantılar her grup için kayıp eğrisini, fonksiyon tahminini ve R² değişimini gösterir.

| Değiştirilen ayar | En düşük MSE veren seçenek | MSE |
| --- | --- | ---: |
| [Aktivasyon](grafikler/tablo1_en_iyi.png) | Tanh | 0,000250 |
| [Öğrenme oranı](grafikler/tablo2_en_iyi.png) | 0,1 | 0,002541 |
| [Optimizasyon](grafikler/tablo3_en_iyi.png) | SGD | 0,002541 |
| [Başlangıç dağılımı](grafikler/tablo4_en_iyi.png) | Uniform | 0,002073 |
| [Gizli katman sayısı](grafikler/tablo5_en_iyi.png) | 1 | 0,002541 |
| [Katman başına nöron](grafikler/tablo6_en_iyi.png) | 2 | 0,002541 |

İki veya daha fazla gizli katmanda bu başlangıçla R² sıfırda kaldı. İki nöronlu dar katmanları derinleştirmek bu çalıştırmada hatayı artırdı. Her satırda yalnızca bir ayar değişti. Üstteki Word raporu önceki eğitime ait olduğundan tanh için orada farklı bir hata değeri var.
