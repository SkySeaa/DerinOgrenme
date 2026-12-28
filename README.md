# Derin Öğrenme

Marmara Üniversitesi · Derin Öğrenme dersi

| Çalışma | Araştırma sorusu | Dosyalar |
| --- | --- | --- |
| [Perceptron](Perceptron/) | Tek katmanlı bir ağ AND ve OR kapılarını nasıl öğrenir? | [AND](Perceptron/and_kapisi.py) · [OR](Perceptron/or_kapisi.py) · [Tek örnek](Perceptron/tek_ornek.py) · [Notebook](Perceptron/perceptron.ipynb) |
| [Ödev 1 · Regresyon](Odev1-Regresyon/) | Altı ağ parametresi tahmin hatasını nasıl etkiler? | [Notebook](Odev1-Regresyon/egitim.ipynb) · [Kod](Odev1-Regresyon/regresyon.py) · [PDF](Odev1-Regresyon/rapor.pdf) · [Aktivasyon sonuçları](Odev1-Regresyon/aktivasyon.csv) |
| [Meta-parametre analizi](Meta-Parametre/) | Regresyonda altı meta-parametrenin etkisinin ayrı notebook analizi | [Notebook](Meta-Parametre/meta_parametre_analizi.ipynb) · [Rapor](Meta-Parametre/rapor.pdf) · [Sonuçlar](Meta-Parametre/deneyler.csv) |
| [Ödev 2 · Diyabet tahmini](Odev2-Diyabet/) | Ön işleme ve model seçimleri kaç diyabet vakasının yakalandığını nasıl etkiler? | [Notebook](Odev2-Diyabet/diyabet.ipynb) · [Kod](Odev2-Diyabet/diyabet.py) · [Rapor](Odev2-Diyabet/rapor.docx) · [Sonuçlar](Odev2-Diyabet/sonuclar.csv) |
| [Ödev 3 · IMDb duygu analizi](Odev3-IMDb/) | Öğrenme oranı ve katman genişliği yorum sınıflandırmasını nasıl etkiler? | [Defter](Odev3-IMDb/imdb_duygu_analizi.ipynb) · [Rapor](Odev3-IMDb/README.md) · [Sonuçlar](Odev3-IMDb/sonuclar.csv) |
| [Karaciğer hastalığı](Odev4-Karaciger/) | Hangi model daha fazla pozitif örnek yakalıyor? | [Notebook](Odev4-Karaciger/egitim.ipynb) · [Kod](Odev4-Karaciger/karsilastirma.py) · [Sonuçlar](Odev4-Karaciger/sonuclar.csv) |

## Ek deneyler

- [Meta-parametre analizi](Meta-Parametre/) regresyon çalışmasının 25 koşulunu ayrı bir defterde sunar; aynı deney sonuçları kullanılır.
- [IMDb LSTM](Odev3-IMDb/LSTM/) ([Notebook](Odev3-IMDb/LSTM/egitim.ipynb)) deneyinde sözcük sırası korunarak 64 ve 128 birimli ağlar karşılaştırıldı.
- [Diyabet verisini indirmek](Odev2-Diyabet/veri_indir.py) için depo kökünde `python Odev2-Diyabet/veri_indir.py` çalıştırın.

## Deneylerden bulgular

| Deney | Gözlem |
| --- | --- |
| [IMDb · LSTM](Odev3-IMDb/LSTM/test.csv) | 128 birimli ağ testte %85,14 doğruluk ve 0,8548 F1 elde etti. |
| [Karaciğer · Beş katlı doğrulama](Odev4-Karaciger/sonuclar.csv) | Random Forest 406 pozitif örneğin 314’ünü, SVM ise 215’ini buldu. |

## Kurulum

Yerel deneyler Python 3.11, TensorFlow 2.18.1, NumPy 1.26.4, pandas 2.2.3, scikit-learn 1.6.1 ve Matplotlib 3.10.0 ile çalıştırıldı.

Python ortamında depo kökünden `python -m pip install -r requirements.txt` komutunu çalıştırın. Her ödevin veri ve çalıştırma adımları kendi klasöründe yer alıyor. Perceptron örnekleri yalnızca Python'un standart kütüphanesini kullanır.

[Karışık](Karışık/) klasöründe ilk yüklenen dosyalar özgün adları ve klasör yapısıyla saklanıyor.

## Kaynaklar

Deney başlıkları için [Deep-Learning ders deposu](https://github.com/muhammedhasancolak-stack/Deep-Learning) incelendi. Yeni deneyler bu depodaki perceptron, regresyon, diyabet ve IMDb çalışmalarının yöntemlerinden yararlanıyor. Karaciğer çalışmasına konu sırasına göre Ödev 4 adı verildi.
