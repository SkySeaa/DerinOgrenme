"""Ödev 2'de kullanılan özgün Kaggle dosyasını indir ve içeriğini doğrula."""
import hashlib
import io
import urllib.request
from pathlib import Path
from zipfile import ZipFile

URL = "https://www.kaggle.com/api/v1/datasets/download/iammustafatz/diabetes-prediction-dataset"
SHA256 = "f233fc470e904201f35310d061cb46ca0a6bc7ca5c3e428b769fb4f87f69929b"
HEDEF = Path(__file__).resolve().parent / "diabetes_prediction_dataset.csv"


def indir():
    if HEDEF.exists():
        print("Mevcut dosya korunuyor", HEDEF.name)
        return
    with urllib.request.urlopen(URL, timeout=60) as yanit:
        with ZipFile(io.BytesIO(yanit.read())) as arsiv:
            veri = arsiv.read(HEDEF.name)
    if hashlib.sha256(veri).hexdigest() != SHA256:
        raise ValueError("Kaggle dosyası deneyde kullanılan sürümden farklı.")
    with HEDEF.open("xb") as dosya:
        dosya.write(veri)
    print("İndirildi ve doğrulandı", HEDEF.name)


if __name__ == "__main__":
    indir()
