# Perceptron ile OR kapısı

[AND, OR ve tek örnek eğitimini hücre hücre gösteren Jupyter Notebook](perceptron.ipynb)

[OR kapısı](or_kapisi.py) dört örneğin hatalarını toplar ve her tur sonunda ağırlıkları günceller. Başlangıç ağırlıkları rastgele seçildiği için öğrenme süresi değişebilir.

| x₁ | x₂ | Hedef |
| --- | --- | --- |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

Bu klasörde `python or_kapisi.py` komutunu çalıştırın. [Tek örnek](tek_ornek.py) için `python tek_ornek.py` kullanın. İkinci örnekte başlangıç ağırlıkları (1, 0) girişini ilk adımda doğru sınıflandırır.


## AND deneyi

[AND kapısı](and_kapisi.py) aynı toplu ağırlık güncellemesini kullanıyor. `python and_kapisi.py` komutuyla 42 başlangıç tohumu kullanıldığında hata 16. turda sıfıra indi. Betik her tahmini hedefle karşılaştırıyor.

| Giriş | AND | OR |
| --- | ---: | ---: |
| 0, 0 | 0 | 0 |
| 0, 1 | 0 | 1 |
| 1, 0 | 0 | 1 |
| 1, 1 | 1 | 1 |

AND için iki girdi de 1 olduğunda eşik aşılır. OR için tek bir 1 yeterlidir.
