"""IMDb üzerinde iki dropout oranını aynı başlangıç ağırlıklarıyla karşılaştır."""
import argparse
import platform
import random
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import tensorflow as tf
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, f1_score, log_loss
from sklearn.model_selection import train_test_split
from tensorflow import keras
from tensorflow.keras import layers

SEED = 42
KLASOR = Path(__file__).resolve().parent


def hazirla():
    veri = pd.read_csv(KLASOR.parent / "Odev3-IMDb" / "veri" / "IMDB Dataset.csv")
    veri = veri.dropna(subset=["review", "sentiment"]).drop_duplicates()
    x = veri.review.str.replace(r"<br\s*/?>", " ", regex=True).str.replace(r"\s+", " ", regex=True).str.strip()
    y = veri.sentiment.str.strip().str.lower().map({"negative": 0, "positive": 1})
    x, xt, y, yt = train_test_split(x, y, stratify=y, test_size=0.2, random_state=SEED)
    x, xv, y, yv = train_test_split(x, y, stratify=y, test_size=0.2, random_state=SEED)
    vektor = TfidfVectorizer(max_features=3000, dtype=np.float32)
    return ((vektor.fit_transform(x), y.to_numpy()), (vektor.transform(xv), yv.to_numpy()),
            (vektor.transform(xt), yt.to_numpy()))


class YorumPartileri(keras.utils.Sequence):
    """Bellekte yalnızca sıradaki partiyi yoğun diziye dönüştür."""
    def __init__(self, veri, boyut, karistir=False):
        super().__init__()
        self.x, self.y = veri
        self.boyut = boyut
        self.sira = np.arange(len(self.y))
        self.rng = np.random.RandomState(SEED) if karistir else None
        self.on_epoch_end()

    def __len__(self):
        return (len(self.y) + self.boyut - 1) // self.boyut

    def __getitem__(self, i):
        ix = self.sira[i*self.boyut:(i+1)*self.boyut]
        return self.x[ix].toarray(), self.y[ix]

    def on_epoch_end(self):
        if self.rng is not None:
            self.rng.shuffle(self.sira)


def model_kur(oran):
    keras.backend.clear_session()
    random.seed(SEED)
    np.random.seed(SEED)
    tf.random.set_seed(SEED)
    model = keras.Sequential([layers.Input(shape=(3000,))])
    for i, genislik in enumerate((128, 64)):
        model.add(layers.Dense(genislik, activation="relu",
                               kernel_initializer=keras.initializers.GlorotUniform(seed=SEED+i)))
        model.add(layers.Dropout(oran, seed=SEED+i))
    model.add(layers.Dense(1, activation="sigmoid",
                           kernel_initializer=keras.initializers.GlorotUniform(seed=SEED+2)))
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model


class EnIyiTur(keras.callbacks.Callback):
    """Eski Jetson Keras sürümlerinde de tüm turları kaydet ve en iyi ağırlıklara dön."""
    def on_train_begin(self, logs=None):
        self.kayip = np.inf

    def on_epoch_end(self, epoch, logs=None):
        if logs["val_loss"] < self.kayip:
            self.kayip = logs["val_loss"]
            self.agirliklar = self.model.get_weights()

    def on_train_end(self, logs=None):
        self.model.set_weights(self.agirliklar)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--tur", type=int, default=20)
    parser.add_argument("--parti", type=int, default=128)
    parser.add_argument("--cikti", type=Path, default=KLASOR / "sonuclar")
    parser.add_argument("--gpu", action="store_true", help="GPU görünmüyorsa çalışmayı durdur")
    args = parser.parse_args()
    if args.tur < 1 or args.parti < 1:
        parser.error("Tur ve parti sayıları pozitif olmalı.")
    gpu = tf.config.list_physical_devices("GPU")
    if args.gpu and not gpu:
        parser.error("TensorFlow GPU bulamadı. Kartın TensorFlow kurulumunu kontrol edin.")
    for cihaz in gpu:
        tf.config.experimental.set_memory_growth(cihaz, True)
    args.cikti.mkdir(parents=True, exist_ok=True)
    sistem = f"{platform.system()} {platform.machine()} | TensorFlow {tf.__version__} | GPU {gpu}"
    sistem += f" | parti {args.parti} | tur {args.tur} | seed {SEED}"
    print(sistem)
    (args.cikti / "ortam.txt").write_text(sistem + "\n", encoding="utf-8")
    egitim, dogrulama, test = hazirla()
    kayitlar = []
    secim = None
    for oran in (0.0, 0.5):
        model = model_kur(oran)
        gecmis = model.fit(YorumPartileri(egitim, args.parti, True), shuffle=False,
                           validation_data=YorumPartileri(dogrulama, args.parti),
                           epochs=args.tur, verbose=2,
                           callbacks=[EnIyiTur()])
        tablo = pd.DataFrame(gecmis.history)
        tablo["tur"] = np.arange(1, len(tablo)+1)
        tablo["dropout"] = oran
        kayitlar.append(tablo)
        plt.plot(tablo.tur, tablo.val_loss, label=f"Doğrulama · {oran}")
        plt.plot(tablo.tur, tablo.loss, linestyle="--", label=f"Eğitim · {oran}")
        if secim is None or tablo.val_loss.min() < secim["kayip"]:
            secim = dict(dropout=oran, tur=int(tablo.val_loss.idxmin())+1, kayip=tablo.val_loss.min())
            secilen = model

    olasilik = secilen.predict(YorumPartileri(test, args.parti), verbose=0).ravel()
    secim.update(dogruluk=accuracy_score(test[1], olasilik >= 0.5),
                 f1=f1_score(test[1], olasilik >= 0.5), log_loss=log_loss(test[1], olasilik))
    print(secim)
    pd.concat(kayitlar).to_csv(args.cikti / "egitim.csv", index=False)
    pd.DataFrame([secim]).to_csv(args.cikti / "test.csv", index=False)
    plt.xlabel("Eğitim turu")
    plt.ylabel("İkili çapraz entropi")
    plt.legend()
    plt.tight_layout()
    plt.savefig(args.cikti / "dropout.png", dpi=150)


if __name__ == "__main__":
    main()
