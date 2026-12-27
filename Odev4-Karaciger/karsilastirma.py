"""ILPD verisinde hasta sınıfını bulma. Her model aynı dış katlarda sınanır."""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import (ConfusionMatrixDisplay, confusion_matrix, f1_score,
                             precision_score, recall_score, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.utils.class_weight import compute_sample_weight
from tensorflow import keras
from tensorflow.keras import layers

KLASOR = Path(__file__).resolve().parent
SEED = 42
SUTUNLAR = ["yas", "cinsiyet", "toplam_bilirubin", "direkt_bilirubin", "alp",
            "alt", "ast", "toplam_protein", "albumin", "ag_orani", "sinif"]


def ag_tahmini(x, y, test):
    # Dış test katı, eğitim turu seçimine ve ön işlemeye katılmaz.
    xa, xd, ya, yd = train_test_split(x, y, test_size=0.2, stratify=y, random_state=SEED)
    hazirlik = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    xa = hazirlik.fit_transform(xa)
    xd = hazirlik.transform(xd)
    keras.backend.clear_session()
    keras.utils.set_random_seed(SEED)
    model = keras.Sequential([
        layers.Input(shape=(xa.shape[1],)),
        layers.Dense(32, activation="relu"),
        layers.Dropout(0.3),
        layers.Dense(16, activation="relu"),
        layers.Dropout(0.3),
        layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer="adam", loss="binary_crossentropy")
    model.fit(xa, ya, sample_weight=compute_sample_weight("balanced", ya),
              validation_data=(xd, yd), epochs=80, batch_size=32, verbose=0,
              callbacks=[keras.callbacks.EarlyStopping(
                  monitor="val_loss", patience=8, restore_best_weights=True)])
    return model.predict(hazirlik.transform(test), verbose=0).ravel()


def metrikler(ad, y, skor, esik):
    tahmin = (skor >= esik).astype(int)
    tn, fp, fn, tp = confusion_matrix(y, tahmin).ravel()
    return dict(model=ad, TN=tn, FP=fp, FN=fn, TP=tp,
                precision=precision_score(y, tahmin, zero_division=0),
                recall=recall_score(y, tahmin), specificity=tn/(tn+fp),
                F1=f1_score(y, tahmin), AUC=roc_auc_score(y, skor))


def main():
    df = pd.read_csv(KLASOR / "ilpd.csv", names=SUTUNLAR)
    print("Satır, tekrar, eksik değer", len(df), df.duplicated().sum(), df.isna().sum().sum())
    df = df.drop_duplicates()
    x = df.drop(columns="sinif").copy()
    x["cinsiyet"] = x.cinsiyet.map({"Female": 0, "Male": 1})
    y = (df.sinif == 1).astype(int).to_numpy()
    print("Sınıf sayıları", np.bincount(y))
    katlar = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEED)
    skorlar = {ad: np.zeros(len(y)) for ad in ["Random Forest", "SVM", "DNN"]}
    satirlar = []
    for kat, (egitim, test) in enumerate(katlar.split(x, y), 1):
        print("Kat", kat)
        xe, xt, ye = x.iloc[egitim], x.iloc[test], y[egitim]
        orman = make_pipeline(SimpleImputer(strategy="median"),
                              RandomForestClassifier(n_estimators=200, min_samples_leaf=3,
                                                     random_state=SEED, class_weight="balanced"))
        svm = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                            SVC(kernel="rbf", class_weight="balanced"))
        skorlar["Random Forest"][test] = orman.fit(xe, ye).predict_proba(xt)[:, 1]
        skorlar["SVM"][test] = svm.fit(xe, ye).decision_function(xt)
        skorlar["DNN"][test] = ag_tahmini(xe, ye, xt)
        for ad, skor in skorlar.items():
            satirlar.append(dict(kat=kat, **metrikler(ad, y[test], skor[test], 0 if ad == "SVM" else 0.5)))

    sonuc = pd.DataFrame(satirlar)
    sonuc.to_csv(KLASOR / "katlar.csv", index=False)
    sayilar = sonuc.groupby("model")[["TN", "FP", "FN", "TP"]].sum()
    ortalama = sonuc.groupby("model")[["precision", "recall", "specificity", "F1", "AUC"]].mean()
    ozet = sayilar.join(ortalama).join(sonuc.groupby("model").F1.std().rename("F1_std"))
    ozet.to_csv(KLASOR / "sonuclar.csv", float_format="%.6f")
    print(ozet.to_string())
    fig, axes = plt.subplots(1, 3, figsize=(11, 4))
    for ax, (ad, row) in zip(axes, sayilar.iterrows()):
        cm = row.to_numpy().reshape(2, 2)
        ConfusionMatrixDisplay(cm, display_labels=["Diğer", "Hasta"]).plot(
            ax=ax, colorbar=False, cmap="Blues")
        ax.set(title=ad, xlabel="Tahmin", ylabel="Gerçek")
    fig.tight_layout()
    fig.savefig(KLASOR / "matrisler.png", dpi=150)


if __name__ == "__main__":
    main()
