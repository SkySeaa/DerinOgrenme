# Ödev 2 · Diyabet tahmini

[Veri işleme, model eğitimi ve kayıtlı sonuçları içeren Jupyter Notebook](diyabet.ipynb)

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

Bu klasörde önce `python veri_indir.py`, ardından `python diyabet.py` çalıştırın. [İndirme betiği](veri_indir.py) [Kaggle Diabetes Prediction Dataset](https://www.kaggle.com/datasets/iammustafatz/diabetes-prediction-dataset) arşivini açar ve CSV dosyasının SHA-256 özetini kontrol eder. Mevcut dosyanın üzerine yazmaz. Veri kaynağında dosya hakları özgün yazarlara aittir.

Eğitim 100.000 kaydı kullanır. Hedef sütunu `diabetes`, kategorik sütunlar `gender` ve `smoking_history`. Deney çıktıları [yeniden_egitim](yeniden_egitim/) klasörüne yazılır.

## Yeni çalıştırma

[Beş karşılaştırmanın sonuçları](yeniden_egitim/odev2_5_tablo_sonuclari.csv) TensorFlow 2.18.1 ile yeniden üretildi. Yukarıdaki tabloda önceki raporun değerleri korunuyor.

| Deney | F1 | Duyarlılık | AUC |
| --- | ---: | ---: | ---: |
| Referans | 0,7992 | 0,6718 | 0,9770 |
| [Tüm kategoriler](yeniden_egitim/tablo1_encoding.png) | 0,8021 | 0,6806 | 0,9768 |
| [5 katlı doğrulama](yeniden_egitim/tablo2_kfold.png) | 0,7953 | 0,6660 | 0,9759 |
| [Ölçeklendirme kapalı](yeniden_egitim/tablo3_scaler.png) | 0,3143 | 0,1865 | 0,9639 |
| [Softmax](yeniden_egitim/tablo4_aktivasyon.png) | 0,8029 | 0,6888 | 0,9771 |
| [MSE](yeniden_egitim/tablo5_loss.png) | 0,8015 | 0,6747 | 0,9747 |

Ölçeklendirme kapandığında 1.700 pozitif kaydın yalnızca 317’si yakalandı. Softmax deneyinde referansa göre 29 ek pozitif örnek bulundu, yanlış pozitif sayısı 16’dan 46’ya çıktı.
