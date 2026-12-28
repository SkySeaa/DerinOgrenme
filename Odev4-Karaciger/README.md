# Karaciğer hastalığı sınıflandırması

[Beş katlı model karşılaştırması ve eğitim kodunu içeren Jupyter Notebook](egitim.ipynb)

[Etkileşimli analiz defterini aç](analiz.ipynb)

[Python kodu](karsilastirma.py) · [Kat başına sonuçlar](katlar.csv) · [Özet](sonuclar.csv) · [Veri](ilpd.csv)

## Hangi model daha fazla pozitif örnek buldu?

Random Forest 406 pozitif örneğin **314’ünü** buldu. SVM 215 örneği buldu ve 24 yanlış pozitif üretti. Aynı sayı Random Forest için 87 oldu. Bu veri üzerinde model seçimi, kaçırılan örneklerle yanlış alarmların nasıl değerlendirildiğine bağlı.

| Model | Duyarlılık | Özgüllük | F1 ± standart sapma | ROC-AUC |
| --- | ---: | ---: | ---: | ---: |
| Random Forest | 0,773 | 0,470 | **0,778 ± 0,015** | 0,731 |
| SVM (RBF) | 0,530 | **0,854** | 0,666 ± 0,035 | **0,748** |
| Derin sinir ağı | 0,581 | 0,793 | 0,698 ± 0,012 | 0,739 |

![Beş test katında biriken sınıflandırma sayıları](matrisler.png)

## Deney düzeni

CSV’deki 583 satırdan 13 birebir tekrar çıkarıldı. Kalan 570 kaydın 406’sında sınıf 1 (hasta), 164’ünde sınıf 2 (diğer) olarak kodlanmış. Her model aynı beş katlı tabakalı ayrımda değerlendirildi. Her satır bir kez testte yer aldı.

Eksik oranlar eğitim bölümünün medyanıyla dolduruldu. SVM ve sinir ağı girdileri eğitimde hesaplanan ortalama ve standart sapmayla ölçeklendi. Sinir ağı için her eğitim katının %20’si erken durdurmaya ayrıldı. Üç modelde de sınıf sıklığına göre ağırlık kullanıldı. Tabloda kat ortalamaları, grafiklerde beş katın toplam sayıları var.

## Yeniden çalıştırma

Bu klasörde `python karsilastirma.py` komutunu çalıştırın. Betik aynı klasördeki iki sonuç tablosunu ve grafiği günceller. Bu ders deneyi yalnızca ILPD içindeki sınıflandırmayı değerlendirir.

Veri kaynağı Ramana ve Venkateswarlu, [ILPD (Indian Liver Patient Dataset)](https://doi.org/10.24432/C5D02C), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). CSV’nin satır sonları düzenlendi. Temizleme işlemleri kodda uygulanır.
