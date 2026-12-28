# Meta-parametre analizi

Regresyon ödevinde altı ağ meta-parametresinin tahmin hatasına etkisini inceleyen çalışmanın ayrı notebook ve rapor sunumu. Özgün çalışma [Ödev 1 – Regresyon](../Odev1-Regresyon/) klasöründe korunmaktadır. Burada aynı deney sonuçları kullanılmıştır; ayrı bir model eğitimi gerçekleştirilmemiştir.

## Dosyalar

- [Jupyter Notebook – eğitim ve analiz](meta_parametre_analizi.ipynb)
- [Python eğitim kodu](regresyon.py)
- [25 koşulun sonuçları (CSV)](deneyler.csv)
- [Regresyon deney raporu (PDF)](rapor.pdf)

## Deneyin amacı ve sonuçları

Ağ, −2 ile 2 arasındaki 21 noktadan **y = 1 + sin(πp/4)** fonksiyonunu öğrenir. Her deneyde bir meta-parametre değiştirilir, diğer ayarlar sabit tutulur. 300 eğitim turundan sonra MSE, RMSE ve R² aynı 21 eğitim noktası üzerinde hesaplanır.

| Parametre | En düşük MSE veren seçenek | MSE | Grafik |
| --- | --- | ---: | --- |
| Aktivasyon fonksiyonu | Tanh | 0,000250 | [Grafik](grafikler/tablo1_en_iyi.png) |
| Öğrenme oranı | 0,1 | 0,002541 | [Grafik](grafikler/tablo2_en_iyi.png) |
| Optimizasyon algoritması | SGD | 0,002541 | [Grafik](grafikler/tablo3_en_iyi.png) |
| Başlangıç dağılımı | Uniform | 0,002073 | [Grafik](grafikler/tablo4_en_iyi.png) |
| Gizli katman sayısı | 1 | 0,002541 | [Grafik](grafikler/tablo5_en_iyi.png) |
| Katmandaki nöron sayısı | 2 | 0,002541 | [Grafik](grafikler/tablo6_en_iyi.png) |

Tanh deneyindeki R² değeri 0,999522'dir. Bu ölçümler eğitim noktalarına aittir; bağımsız test başarısı değildir. Her tablodaki en iyi seçenek kendi deney grubuna aittir, bunların birleştirilmesiyle yeni bir model denenmiş değildir. Önceki PDF/Word raporundaki ölçümler eski çalıştırmayla ilgili olduğundan farklı değerler içerebilir.

## Çalıştırma

Depo kökünde `python -m pip install -r requirements.txt` ve `jupyter lab` çalıştırın. Defterin ilk bölümü kayıtlı CSV'yi gösterir; yeniden eğitim isterseniz eğitim modu hücresindeki `YENIDEN_EGIT` değerini `True` yapıp tüm hücreleri çalıştırın.

Bu klasörden `python regresyon.py` komutuyla da altı deney grubunu tekrar çalıştırabilirsiniz.
