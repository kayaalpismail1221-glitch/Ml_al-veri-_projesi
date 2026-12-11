"""Proje genelinde kullanılan sabitler: dosya yolları, seed, değişken listeleri, bölme tanımları."""
from pathlib import Path

# --- Yollar ---
ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = ROOT / "data" / "raw" / "online_shoppers_intention.csv"
PROCESSED_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "reports" / "figures"
PRED_DIR = ROOT / "reports" / "tahminler"   # 06'daki test tahminleri (csv)

# --- Tekrarlanabilirlik (slayt 51) ---
RANDOM_STATE = 42

# --- Hedef ve değişkenler ---
TARGET = "Revenue"

NUM_COLS = [
    "Administrative", "Administrative_Duration",
    "Informational", "Informational_Duration",
    "ProductRelated", "ProductRelated_Duration",
    "BounceRates", "ExitRates", "PageValues", "SpecialDay",
]

# Sayıyla kodlanmış ama sayısal anlamı olmayan değişkenler de burada (slayt 24): one-hot yapılacak.
CAT_COLS = ["Month", "OperatingSystems", "Browser", "Region", "TrafficType", "VisitorType", "Weekend"]

# Google Analytics'ten gelen sayfa metrikleri (sızıntı deneyinde kullanılabilir)
GA_COLS = ["BounceRates", "ExitRates", "PageValues"]

# --- Bölmeler ---
# Rastgele (tabakalı) bölme oranları: eğitim / doğrulama / test
RANDOM_SPLIT = {"train": 0.70, "val": 0.15, "test": 0.15}

# Zamana göre bölme (proje katkısı 2). Veride Ocak ve Nisan yok; Haziran "June" diye yazılmış.
# Not: Veride yıl bilgisi yok, ayların aynı takvim yılına ait olduğu varsayılıyor.
MONTH_ORDER = ["Feb", "Mar", "May", "June", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
TIME_SPLIT = {
    "train": ["Feb", "Mar", "May", "June", "Jul", "Aug"],
    "val": ["Sep", "Oct"],
    "test": ["Nov", "Dec"],
}

# --- Final seçimleri (04_deneyler, Adım 4) ---
# Hepsi eğitim / doğrulama verisiyle seçildi. 05 ve 06 bu değerleri kullanır.
# Test sonucuna bakıp DEĞİŞTİRİLMEZ (slayt 34).
FINAL_RF_PARAMS = {"n_estimators": 200, "min_samples_leaf": 10, "max_features": 0.3}
FINAL_THRESHOLD = 0.270          # ana model: rastgele bölme, 17 özellik
FINAL_THRESHOLD_NO_PV = 0.307    # ikincil: rastgele bölme, PageValues olmadan
FINAL_THRESHOLD_TIME = 0.319     # ikincil: zaman bölmesi, Month olmadan

# --- Diğer modellerin doğrulamada seçilen eşikleri (02 ve 03) ---
# 04_deneyler Adım 5'teki 5 katlı karşılaştırmada her model kendi eşiğiyle ölçülür.
# Orada yeniden seçilmez; doğrulamada F1'i en yüksek yapan değerler.
THRESHOLD_LR = 0.609     # 02, Adım 9: lojistik regresyon (class_weight="balanced")
THRESHOLD_TREE = 0.333   # 03, Adım 4: karar ağacı (max_depth=5)
THRESHOLD_GB = 0.280     # 03, Adım 10: Gradient Boosting (varsayılan ayarlar, sonradan eklendi)
