# Ödev 3 · IMDb yorumlarında duygu analizi

[Deney defteri](imdb_duygu_analizi.ipynb) · [Test sonuçları (CSV)](sonuclar.csv) · [Karşılaştırma grafiği](karsilastirma.png)

## Ek deneyler

- [LSTM deney raporu](LSTM/) ve [eğitim kodu](lstm.py) ile kelime dizilerinin sınıflandırılması
- [Dropout laboratuvarı](../Lab-Jetson-TX2/) ile aynı TF-IDF ağının 20 tur boyunca izlenmesi

## Yöntem

Olumlu ve olumsuz film yorumlarını ayırmak için eksik ve yinelenen kayıtlar çıkarıldı. Kalan 49.582 yorumun %20'si test için ayrıldı. Eğitim metinlerinden öğrenilen TF-IDF sözlüğü en fazla 3.000 özellik içeriyor. İki gizli katmanın her birinde ReLU ve %30 dropout kullanıldı. Her model dört tur eğitildi.

## Üç deneyin sonuçları

| Deney | Öğrenme oranı | Gizli katmanlar | Doğruluk | F1 | Log loss |
| --- | ---: | ---: | ---: | ---: | ---: |
| Temel model | 0,001 | 128 → 64 | %87,47 | **0,8800** | 0,3086 |
| Yüksek öğrenme oranı | 0,005 | 128 → 64 | %86,68 | 0,8631 | 0,3699 |
| Daha geniş ağ | 0,001 | 256 → 128 | **%87,59** | 0,8799 | **0,3083** |

Öğrenme oranını beş katına çıkarmak doğruluğu 0,79 yüzde puan düşürdü. Gizli katmanları iki katına genişletmek doğruluğu 0,12 yüzde puan artırdı. Temel model ile geniş ağın F1 farkı yalnızca 0,0001. Bu değerler özgün defterdeki tek eğitim çalıştırmasına dayanıyor.

![Doğrulama kaybı ve test ölçümleri](karsilastirma.png)

## Çalıştırma

Bu klasörde `jupyter lab` komutunu çalıştırın. [Duygu analizi defterini](imdb_duygu_analizi.ipynb) açıp hücreleri sırayla çalıştırın. Defter [yorum verisini](veri/IMDB%20Dataset.csv) yerel klasörden okur ve grafiği aynı klasöre kaydeder.

[Ek klasöründe](Ek/) orijinal Colab defteri ve ayrı film inceleme defteri bulunuyor. Film inceleme defteri Kaggle ortamındaki `IMBD.csv` dosyasını kullanır.
