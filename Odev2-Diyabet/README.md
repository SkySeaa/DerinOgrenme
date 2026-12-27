# Ödev 2 · Diyabet tahmini

[Deney kodu](diyabet.py) · [Rapor (Word)](rapor.docx) · [Tüm metrikler (CSV)](sonuclar.csv)

128, 64 ve 32 nöronlu üç gizli katmanla kurulan ağda beş değişiklik ayrı ayrı incelendi. Tablodaki değerler raporun sonuç bölümünden alındı. Deney adına tıklayarak ilgili karmaşıklık matrislerini açabilirsiniz.

| Deney | Duyarlılık | F1 | AUC |
| --- | ---: | ---: | ---: |
| Temel model | 0,666 | 0,795 | 0,977 |
| [Tüm kategorileri koruma](tablolar/tablo1_encoding.png) | 0,685 | 0,798 | 0,977 |
| [5 katlı çapraz doğrulama](tablolar/tablo2_kfold.png) | 0,665 | 0,796 | 0,976 |
| [Ölçeklendirmeyi kaldırma](tablolar/tablo3_scaler.png) | 0,299 | 0,461 | 0,964 |
| [İki çıkışlı Softmax](tablolar/tablo4_aktivasyon.png) | 0,672 | **0,799** | 0,977 |
| [MSE kaybı](tablolar/tablo5_loss.png) | 0,674 | 0,798 | 0,975 |

Ölçeklendirme kaldırıldığında testte kaçırılan pozitif örnek sayısı 568'den 1.191'e çıktı. Çapraz doğrulama satırı 100.000 örneği, diğer satırlar 20.000 test örneğini kapsıyor.

## Çalıştırma

Raporun kullandığı `diabetes_prediction_dataset.csv` dosyasını bu klasöre koyun. Dosya depoda bulunmuyor. Hedef sütunu `diabetes`, kategorik sütunlar `gender` ve `smoking_history`.

`python diyabet.py` komutu beş karşılaştırma grafiğini ve `odev2_5_tablo_sonuclari.csv` dosyasını çalışma dizinine kaydeder.
