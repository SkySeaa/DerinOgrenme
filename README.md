# Derin Öğrenme

Marmara Üniversitesi · Derin Öğrenme dersi

| Çalışma | Araştırma sorusu | Dosyalar |
| --- | --- | --- |
| [Perceptron](Perceptron/) | Tek katmanlı bir ağ AND ve OR kapılarını nasıl öğrenir? | [AND](Perceptron/and_kapisi.py) · [OR](Perceptron/or_kapisi.py) · [Tek örnek](Perceptron/tek_ornek.py) |
| [Ödev 1 · Regresyon](Odev1-Regresyon/) | Altı ağ parametresi tahmin hatasını nasıl etkiler? | [Kod](Odev1-Regresyon/regresyon.py) · [PDF](Odev1-Regresyon/rapor.pdf) · [Aktivasyon sonuçları](Odev1-Regresyon/aktivasyon.csv) |
| [Ödev 2 · Diyabet tahmini](Odev2-Diyabet/) | Ön işleme ve model seçimleri kaç diyabet vakasının yakalandığını nasıl etkiler? | [Kod](Odev2-Diyabet/diyabet.py) · [Rapor](Odev2-Diyabet/rapor.docx) · [Sonuçlar](Odev2-Diyabet/sonuclar.csv) |
| [Ödev 3 · IMDb duygu analizi](Odev3-IMDb/) | Öğrenme oranı ve katman genişliği yorum sınıflandırmasını nasıl etkiler? | [Defter](Odev3-IMDb/imdb_duygu_analizi.ipynb) · [Rapor](Odev3-IMDb/README.md) · [Sonuçlar](Odev3-IMDb/sonuclar.csv) |
| [Karaciğer hastalığı](Odev4-Karaciger/) | Hangi model daha fazla pozitif örnek yakalıyor? | [Kod](Odev4-Karaciger/karsilastirma.py) · [Sonuçlar](Odev4-Karaciger/sonuclar.csv) |
| [IMDb · Dropout laboratuvarı](Lab-Jetson-TX2/) | Dropout eğitim ile doğrulama arasındaki farkı nasıl etkiliyor? | [Kod](Lab-Jetson-TX2/dropout.py) · [CPU deneyi](Lab-Jetson-TX2/yerel/egitim.csv) · [TX2 adımları](Lab-Jetson-TX2/README.md) |

## Ek deneyler

- [Regresyon](Odev1-Regresyon/deneyler.csv) çalışmasında altı başlık altında 25 koşul denendi.
- [IMDb LSTM](Odev3-IMDb/LSTM/) deneyinde sözcük sırası korunarak 64 ve 128 birimli ağlar karşılaştırıldı.
- [Diyabet verisini indirmek](Odev2-Diyabet/veri_indir.py) için depo kökünde `python Odev2-Diyabet/veri_indir.py` çalıştırın.

## Deneylerden bulgular

| Deney | Gözlem |
| --- | --- |
| [IMDb · LSTM](Odev3-IMDb/LSTM/test.csv) | 128 birimli ağ testte %85,14 doğruluk ve 0,8548 F1 elde etti. |
| [Karaciğer · Beş katlı doğrulama](Odev4-Karaciger/sonuclar.csv) | Random Forest 406 pozitif örneğin 314’ünü, SVM ise 215’ini buldu. |
| [IMDb · Dropout](Lab-Jetson-TX2/yerel/dropout.png) | Yerel CPU deneyinde 20. turdaki doğrulama kaybı 0,843’ten 0,587’ye düştü. |

## Kurulum

Yerel deneyler Python 3.11, TensorFlow 2.18.1, NumPy 1.26.4, pandas 2.2.3, scikit-learn 1.6.1 ve Matplotlib 3.10.0 ile çalıştırıldı.

Python ortamında depo kökünden `python -m pip install -r requirements.txt` komutunu çalıştırın. Her ödevin veri ve çalıştırma adımları kendi klasöründe yer alıyor. Perceptron örnekleri yalnızca Python'un standart kütüphanesini kullanır.

[Karışık](Karışık/) klasöründe ilk yüklenen dosyalar özgün adları ve klasör yapısıyla saklanıyor.

## Kaynaklar

Deney başlıkları için [Deep-Learning ders deposu](https://github.com/muhammedhasancolak-stack/Deep-Learning) incelendi. Yeni deneyler bu depodaki perceptron, regresyon, diyabet ve IMDb çalışmalarının yöntemlerinden yararlanıyor. Karaciğer çalışmasına konu sırasına göre Ödev 4 adı verildi. Jetson klasöründe yerel CPU ölçümleri ve kartta uygulama yönergeleri bulunuyor.
