"""Ödev 3'teki yorumlar üzerinde LSTM kapasitesi ve dropout karşılaştırması."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.metrics import accuracy_score, f1_score, log_loss
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers

KLASOR = Path(__file__).resolve().parent
SEED = 42


def veriyi_hazirla():
    df = pd.read_csv(KLASOR / "veri" / "IMDB Dataset.csv")
    df = df.dropna(subset=["review", "sentiment"]).drop_duplicates()
    yorum = (df.review.str.replace(r"<br\s*/?>", " ", regex=True)
             .str.replace(r"\s+", " ", regex=True).str.strip())
    etiket = df.sentiment.str.strip().str.lower().map({"negative": 0, "positive": 1})
    egitim, test = train_test_split(
        np.arange(len(df)), stratify=etiket, test_size=0.2, random_state=SEED
    )
    egitim, dogrulama = train_test_split(
        egitim, stratify=etiket.iloc[egitim], test_size=0.2, random_state=SEED
    )
    sozluk = layers.TextVectorization(max_tokens=10000, output_sequence_length=160)
    sozluk.adapt(tf.data.Dataset.from_tensor_slices(yorum.iloc[egitim].to_numpy()).batch(256))

    def donustur(indeks):
        metinler = yorum.iloc[indeks].to_numpy()
        x = np.concatenate([sozluk(metinler[i:i+256]).numpy()
                            for i in range(0, len(indeks), 256)])
        return x, etiket.iloc[indeks].to_numpy(dtype="float32")

    return donustur(egitim), donustur(dogrulama), donustur(test)


def deney_calistir(egitim, dogrulama, birim, oran, tur):
    keras.backend.clear_session()
    keras.utils.set_random_seed(SEED)
    model = keras.Sequential([
        layers.Input(shape=(160,), dtype="int32"),
        layers.Embedding(10000, 32, mask_zero=True),
        layers.LSTM(birim),
        layers.Dropout(oran),
        layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    gecmis = model.fit(*egitim, validation_data=dogrulama, epochs=tur, batch_size=256,
                       callbacks=[keras.callbacks.EarlyStopping(
                           monitor="val_loss", patience=2, restore_best_weights=True)], verbose=2)
    kayip = gecmis.history["val_loss"]
    return model, {"birim": birim, "dropout": oran, "en_iyi_tur": int(np.argmin(kayip))+1,
                   "dogrulama_kaybi": min(kayip)}, kayip


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tur", type=int, default=4)
    args = parser.parse_args()
    egitim, dogrulama, test = veriyi_hazirla()
    print("Eğitim, doğrulama, test", len(egitim[0]), len(dogrulama[0]), len(test[0]))
    klasor = KLASOR / "LSTM"
    klasor.mkdir(exist_ok=True)
    en_iyi = None
    satirlar = []
    for birim, oran in [(64, 0.5), (64, 0.2), (128, 0.5)]:
        print("Birim", birim, "Dropout", oran)
        model, satir, kayip = deney_calistir(egitim, dogrulama, birim, oran, args.tur)
        satirlar.append(satir)
        plt.plot(range(1, len(kayip)+1), kayip, marker="o", label=f"{birim} birim · p={oran}")
        if en_iyi is None or satir["dogrulama_kaybi"] < en_iyi["dogrulama_kaybi"]:
            en_iyi = satir
            secilen = model

    # Test kümesini yalnızca doğrulama kaybı ile seçilen model için aç.
    olasilik = secilen.predict(test[0], batch_size=256, verbose=0).ravel()
    sonuc = dict(en_iyi, dogruluk=accuracy_score(test[1], olasilik >= 0.5),
                 f1=f1_score(test[1], olasilik >= 0.5), log_loss=log_loss(test[1], olasilik))
    print(sonuc)
    pd.DataFrame(satirlar).to_csv(klasor / "deneyler.csv", index=False)
    pd.DataFrame([sonuc]).to_csv(klasor / "test.csv", index=False)
    plt.xlabel("Eğitim turu")
    plt.ylabel("Doğrulama kaybı")
    plt.xticks(range(1, args.tur+1))
    plt.legend()
    plt.tight_layout()
    plt.savefig(klasor / "kayip.png", dpi=150)


if __name__ == "__main__":
    main()
