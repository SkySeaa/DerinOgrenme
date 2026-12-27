# IMDb üzerinde dropout deneyi

[Etkileşimli analiz defterini aç](analiz.ipynb)

[Deney kodu](dropout.py) · [Tur bazında ölçümler](yerel/egitim.csv) · [Test ölçümleri](yerel/test.csv) · [Çalışma ortamı](yerel/ortam.txt)

## Dropout aşırı öğrenmeyi ne kadar azaltıyor?

Ödev 3’teki 49.582 yorum ve 3.000 TF-IDF özelliği kullanıldı. İki model aynı başlangıç ağırlıkları, aynı veri sırası ve 128 → 64 gizli katmanlarıyla 20 tur eğitildi. Her iki gizli katmandan sonra uygulanan dropout oranı değiştirildi.

| Dropout | En iyi tur | En düşük doğrulama kaybı | Son tur doğrulama kaybı | Son tur doğruluğu (doğrulama) |
| --- | ---: | ---: | ---: | ---: |
| 0 | 2 | 0,2755 | 0,8427 | %87,52 |
| 0,5 | 2 | 0,2682 | 0,5872 | %87,63 |

İki modelde de ikinci turdan sonra doğrulama kaybı yükseldi. Dropout son turdaki kaybı 0,2555 azalttı. En düşük doğrulama kaybı ile seçilen **ikinci turdaki dropout’lu model** 9.917 test yorumunda %88,24 doğruluk ve 0,8839 F1 elde etti.

![Eğitim ve doğrulama kayıpları](yerel/dropout.png)

## Yerel deney ve Jetson TX2 çalıştırması

Yukarıdaki sonuçlar **Windows CPU** üzerinde TensorFlow 2.18.1 ile ölçüldü. TX2 ölçümü bekliyor. Kod belleği sınırlamak için seyrek TF-IDF matrisini her seferinde bir parti halinde yoğun diziye dönüştürüyor.

1. Depoda `Odev3-IMDb/veri/IMDB Dataset.csv` dosyasının da bulunduğunu kontrol edin.
2. Yerel deneyi tekrarlamak için bu klasörde `python dropout.py --cikti tekrar` çalıştırın.
3. Jetson TX2 üzerinde JetPack sürümüyle uyumlu NVIDIA TensorFlow, NumPy, pandas, Matplotlib ve scikit-learn kurulu ortamı kullanın. Kartta bu klasörden `MPLBACKEND=Agg python3 dropout.py --gpu --parti 128 --cikti tx2` çalıştırın.
4. `tx2/ortam.txt` içindeki GPU bilgisini kontrol edin. `egitim.csv`, `test.csv` ve `dropout.png` aynı dizine yazılır. GPU algılanmazsa komut eğitimden önce durur. Bellek yetmezse iki modeli birlikte `--parti 64` ile yeniden çalıştırın ve parti değişikliğini karşılaştırmada belirtin.
