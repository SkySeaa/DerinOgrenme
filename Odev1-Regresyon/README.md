# Ödev 1 · Sinir ağı ile regresyon

[Python kodu](regresyon.py) · [Genel rapor (PDF)](rapor.pdf) · [Aktivasyon raporu (Word)](aktivasyon.docx) · [Sonuç tablosu (CSV)](aktivasyon.csv)

Ağ, −2 ile 2 arasındaki 21 noktadan **y = 1 + sin(πp/4)** fonksiyonunu öğrenir. Altı deneyde sırasıyla aktivasyon fonksiyonu, öğrenme oranı, optimizasyon algoritması, başlangıç ağırlıklarının dağılımı, gizli katman sayısı ve nöron sayısı değiştirilir.

## Aktivasyon karşılaştırması

Word raporunda yer alan yedi seçenek arasında **Tanh** en düşük ortalama karesel hatayı verdi. MSE 0,00010 ve R² 0,99980 olarak ölçüldü. ReLU ise 20,56 saniyeyle en kısa eğitim süresine sahipti.

[Şekil 1](grafikler/sekil1.png) · [Şekil 2](grafikler/sekil2.png) · [Şekil 3](grafikler/sekil3.png)

## Çalıştırma

Bu klasörde `python regresyon.py` komutunu çalıştırın. Program veriyi üretir, deney tablolarını terminale yazdırır ve her deneyde MSE değeri en düşük modelin grafiğini `grafikler/` klasörüne kaydeder. CSV ve üç şekil Word raporundan aktarılmıştır.
