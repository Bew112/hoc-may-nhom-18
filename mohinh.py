# -*- coding: utf-8 -*-
"""Huấn luyện và dự đoán. Mô hình được huấn luyện ở nền khi server khởi động."""
import os
import threading
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, f1_score, roc_auc_score,
                             recall_score, confusion_matrix)
from hangso import CAC_COT, TEN_VI, NHOM, NHAN_VI, THU_TU_NHAN

THU_MUC = os.path.dirname(os.path.abspath(__file__))
DUONG_DAN_DATA = os.path.join(THU_MUC, "data.csv")


CAC_O_CHINH = [
    "Curricular units 1st sem (enrolled)", "Curricular units 1st sem (approved)",
    "Curricular units 1st sem (grade)", "Curricular units 2nd sem (enrolled)",
    "Curricular units 2nd sem (approved)", "Curricular units 2nd sem (grade)",
    "Age at enrollment", "Admission grade",
    "Tuition fees up to date", "Debtor", "Scholarship holder", "Gender",
]
CAC_O_NHI_PHAN = ["Tuition fees up to date", "Debtor", "Scholarship holder", "Gender",
                  "Displaced", "Educational special needs", "International"]
GIOI_HAN = {  
    "Curricular units 1st sem (enrolled)": (0, 30, 1),
    "Curricular units 1st sem (approved)": (0, 30, 1),
    "Curricular units 1st sem (grade)": (0, 20, 0.1),
    "Curricular units 2nd sem (enrolled)": (0, 30, 1),
    "Curricular units 2nd sem (approved)": (0, 30, 1),
    "Curricular units 2nd sem (grade)": (0, 20, 0.1),
    "Age at enrollment": (16, 70, 1),
    "Admission grade": (0, 200, 0.5),
}

TRANG_THAI = {"san_sang": False, "loi": None}
_DATA = {}
_KHOA = threading.Lock()


def chuan_hoa_ten_cot(df):
    df = df.copy()
    df.columns = [str(c).strip().replace("\t", "") for c in df.columns]
    return df.rename(columns={"Nationality": "Nacionality"})


def doc_csv(nguon):
    df = None
    for sep in (";", ","):
        if hasattr(nguon, "seek"):
            nguon.seek(0)
        df = pd.read_csv(nguon, sep=sep)
        if df.shape[1] > 1:
            break
    return chuan_hoa_ten_cot(df)


def muc_canh_bao(p):
    return "Thấp" if p <= 0.33 else ("Cao" if p > 0.66 else "Trung bình")


def _huan_luyen():
    try:
        if not os.path.exists(DUONG_DAN_DATA):
            raise FileNotFoundError("Không tìm thấy file data.csv cùng thư mục với app.py")
        df = doc_csv(DUONG_DAN_DATA)
        thieu = [c for c in CAC_COT + ["Target"] if c not in df.columns]
        if thieu:
            raise ValueError("data.csv thiếu cột: " + ", ".join(thieu))
        X, y3 = df[CAC_COT].astype(float), df["Target"]
        y2 = (y3 == "Dropout").astype(int)
        X_tr, X_te, y3_tr, y3_te, y2_tr, y2_te = train_test_split(
            X, y3, y2, test_size=0.2, stratify=y3, random_state=42)
        tham_so = dict(n_estimators=200, class_weight="balanced", random_state=42, n_jobs=1)
        m3 = RandomForestClassifier(**tham_so).fit(X_tr, y3_tr)
        m2 = RandomForestClassifier(**tham_so).fit(X_tr, y2_tr)
        p3 = m3.predict(X_te)
        p2 = m2.predict_proba(X_te)[:, 1]
        qt = pd.Series(m2.feature_importances_, index=CAC_COT).sort_values(ascending=False)
        _DATA.update({
            "m3": m3, "m2": m2, "trung_vi": X_tr.median(),
            "min": X.min(), "max": X.max(),
            "so_sv": len(df),
            "phan_bo": {NHAN_VI[k]: int(v) for k, v in y3.value_counts().items()},
            "danh_gia": {
                "so_train": len(X_tr), "so_test": len(X_te),
                "acc3": round(accuracy_score(y3_te, p3), 4),
                "f1_3": round(f1_score(y3_te, p3, average="macro"), 4),
                "auc2": round(roc_auc_score(y2_te, p2), 4),
                "f1_2": round(f1_score(y2_te, (p2 >= 0.5).astype(int)), 4),
                "recall2": round(recall_score(y2_te, (p2 >= 0.5).astype(int)), 4),
                "nhan": [NHAN_VI[k] for k in THU_TU_NHAN],
                "ma_tran": confusion_matrix(y3_te, p3, labels=THU_TU_NHAN).tolist(),
                "top": [{"ten": TEN_VI[c], "gia_tri": round(float(v), 4)}
                        for c, v in qt.head(10).items()],
            },
        })
        TRANG_THAI["san_sang"] = True
    except Exception as e:  # hiển thị lỗi cho người dùng thay vì sập server
        TRANG_THAI["loi"] = str(e)


def khoi_dong():
    with _KHOA:
        if _DATA or TRANG_THAI["loi"] or getattr(khoi_dong, "da_chay", False):
            return
        khoi_dong.da_chay = True
    threading.Thread(target=_huan_luyen, daemon=True).start()


def schema():
    tv, lo, hi = _DATA["trung_vi"], _DATA["min"], _DATA["max"]
    cac_o = []
    for c in CAC_COT:
        o = {"cot": c, "ten": TEN_VI[c], "chinh": c in CAC_O_CHINH,
             "kieu": "nhi_phan" if c in CAC_O_NHI_PHAN else "so",
             "mac_dinh": round(float(tv[c]), 2)}
        if c in GIOI_HAN:
            o["min"], o["max"], o["buoc"] = GIOI_HAN[c]
        else:
            o["min"], o["max"], o["buoc"] = float(lo[c]), float(hi[c]), "any"
        if o["kieu"] == "nhi_phan":
            o["mac_dinh"] = int(round(float(tv[c]))) if float(tv[c]) in (0.0, 1.0) else 0
            o["nhan"] = {"1": "Nam", "0": "Nữ"} if c == "Gender" else {"1": "Có", "0": "Không"}
        cac_o.append(o)
    # sắp thứ tự: ô chính trước theo CAC_O_CHINH
    cac_o.sort(key=lambda o: (CAC_O_CHINH.index(o["cot"]) if o["chinh"] else 99))
    return cac_o


def nguyen_nhan_chinh(X):
    m2, tv = _DATA["m2"], _DATA["trung_vi"]
    p0 = m2.predict_proba(X)[:, 1]
    giam = {}
    for ten, cot in NHOM.items():
        X2 = X.copy()
        for c in cot:
            X2[c] = tv[c]
        giam[ten] = p0 - m2.predict_proba(X2)[:, 1]
    bang = pd.DataFrame(giam)
    ten = bang.idxmax(axis=1)
    ten[bang.max(axis=1) < 0.02] = "Không nổi bật"
    return ten.values, bang


def du_doan_mot(gia_tri):
    tv = _DATA["trung_vi"]
    hang = {}
    for c in CAC_COT:
        v = gia_tri.get(c, tv[c])
        try:
            v = float(v)
        except (TypeError, ValueError):
            v = float(tv[c])
        hang[c] = v
    X = pd.DataFrame([hang])[CAC_COT]
    p = float(_DATA["m2"].predict_proba(X)[0, 1])
    xs3 = dict(zip(_DATA["m3"].classes_, _DATA["m3"].predict_proba(X)[0]))
    nn, bang = nguyen_nhan_chinh(X)
    return {
        "xac_suat_bo_hoc": round(p, 4),
        "muc": muc_canh_bao(p),
        "du_doan": NHAN_VI[max(xs3, key=xs3.get)],
        "xac_suat_3_lop": {NHAN_VI[k]: round(float(v), 4) for k, v in xs3.items()},
        "nguyen_nhan": nn[0],
        "giam_theo_nhom": {k: round(float(v), 4) for k, v in bang.iloc[0].items()},
    }


def du_doan_nhieu(df):
    thieu = [c for c in CAC_COT if c not in df.columns]
    if thieu:
        raise ValueError("File thiếu cột: " + ", ".join(thieu[:6]) + ("..." if len(thieu) > 6 else ""))
    X = df[CAC_COT].astype(float)
    X = X.fillna(_DATA["trung_vi"])
    p = _DATA["m2"].predict_proba(X)[:, 1]
    nn, _ = nguyen_nhan_chinh(X)
    d3 = _DATA["m3"].predict(X)
    hang = []
    for i in range(len(X)):
        hang.append({"stt": i + 1, "xac_suat": round(float(p[i]), 4),
                     "muc": muc_canh_bao(p[i]), "nguyen_nhan": nn[i],
                     "du_doan": NHAN_VI[d3[i]]})
    return hang
