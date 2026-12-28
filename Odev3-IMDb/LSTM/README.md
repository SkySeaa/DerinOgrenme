# IMDb yorumlarında LSTM deneyi

[Model eğitimi ve kayıtlı sonuçları içeren Jupyter Notebook](egitim.ipynb)

[Etkileşimli analiz defterini aç](analiz.ipynb)

[Eğitim kodu](../lstm.py) · [Doğrulama ölçümleri](deneyler.csv) · [Test sonucu](test.csv)

## Sözcüklerin sırasını korumak

Ödev 3’teki TF-IDF modeliyle aynı yorumları ve aynı test ayrımını kullanıldı. LSTM için yorumları ilk 160 sözcük konumuyla temsil edildi. Kısa yorumlardaki dolgu indeksini maskelendi. En fazla 10.000 girişli sözlük yalnızca 31.732 eğitim yorumundan öğrenildi. Doğrulama için 7.933, test için 9.917 yorum ayrıldı.

Her sözcük 32 boyutlu bir vektöre dönüştürüldü. LSTM’nin ardından dropout ve tek sigmoid çıkışı kullanıldı. Adam ile en fazla dört tur eğitim yapıldı. İki tur üst üste doğrulama kaybı iyileşmezse eğitim durdu. Her modelin en iyi ağırlıkları geri yüklendi.

| LSTM birimi | Dropout | En iyi tur | Doğrulama kaybı |
| ---: | ---: | ---: | ---: |
| 64 | 0,5 | 3 | 0,3512 |
| 64 | 0,2 | 1 | 0,3568 |
| 128 | 0,5 | 2 | **0,3372** |

![Üç LSTM deneyinin doğrulama kaybı](kayip.png)

## Test sonucu

64 birimde dropout oranını 0,5’ten 0,2’ye indirmek doğrulama kaybını 0,0056 artırdı. Dropout sabitken birim sayısını 128’e çıkarmak kaybı 0,0140 düşürdü. Bu nedenle **128 birim, 0,5 dropout ve ikinci tur** seçildi.

Seçilen model testte **%85,14 doğruluk**, **0,8548 F1** ve **0,3530 logaritmik kayıp** elde etti. İlk ödev defterindeki geniş TF-IDF ağı %87,59 doğruluk elde etmişti. Bu karşılaştırmada metin temsili, eğitim ayarları ve doğrulama bölümü de değiştiği için fark tek başına LSTM’ye bağlanamaz.

## Çalıştırma

Bu klasörden `python ../lstm.py` komutunu çalıştırın. Kod bir üst dizindeki yorum dosyasını okur. Sonuçlar bu klasörde güncellenir.
