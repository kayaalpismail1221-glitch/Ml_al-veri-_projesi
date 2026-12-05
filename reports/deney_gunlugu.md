# Deney Günlüğü

Slayt 51: "Minimum deney günlüğü: veri sürümü, bölme, özellikler, model, parametreler, metrik, tarih."
Her deneyden sonra bir satır ekleyin; başarısız denemeleri de yazın.

**Veri sürümü:** `online_shoppers_intention.csv`, UCI id 468, 12.330 satır (tekrarlar silinince: 12.205 satır, alışveriş oranı %15,6)

| # | Tarih | Notebook | Bölme | Özellikler | Model | Parametreler | Eşik | PR-AUC (val) | F1 (val) | Not |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-05 | 02_baseline | rastgele 70/15/15 | 17 sütun (tümü) | DummyClassifier | strategy="most_frequent" | 0,5 | 0,156 | 0,000 | Accuracy 0,844 ama recall 0: accuracy tuzağı |
| 2 | 2026-12-05 | 02_baseline | rastgele 70/15/15 | sadece PageValues | Kural: PageValues > 0 | — | — | 0,475 | 0,655 | Recall 0,794, precision 0,558. Asıl çıta bu kural |
| 3 | 2026-12-05 | 02_baseline | rastgele 70/15/15 | 17 sütun, Pipeline (ölçek + one-hot) | LogisticRegression | max_iter=2000 | 0,5 | 0,673 | 0,518 | 0,5 eşiğinde çok temkinli: recall 0,385 |
| 4 | 2026-12-05 | 02_baseline | rastgele 70/15/15 | 17 sütun, Pipeline | LogisticRegression | + class_weight="balanced" (tek değişiklik) | 0,5 | 0,683 | 0,607 | Recall 0,776, accuracy 0,843'e düştü |
| 5 | 2026-12-05 | 02_baseline | rastgele 70/15/15 | 17 sütun, Pipeline | LogisticRegression | class_weight="balanced" | 0,609 (val'de F1 en yüksek) | 0,683 | 0,648 | Kuralın F1'ini (0,655) geçemedi; PR-AUC'ta açık farkla önde |
| 6 | 2026-12-05 | 03_modeller | rastgele 70/15/15 | 17 sütun, Pipeline (ölçeksiz + one-hot) | DecisionTreeClassifier | max_depth=5, random_state=42 | 0,333 | 0,681 | 0,681 | F1'de kuralı ilk geçen model; ilk bölünme PageValues <= 1,12 |
| 7 | 2026-12-05 | 03_modeller | rastgele 70/15/15 | 17 sütun, Pipeline (ölçeksiz + one-hot) | RandomForestClassifier | n_estimators=200, diğerleri varsayılan | 0,245 | 0,724 | 0,661 | PR-AUC'ta en iyi; eğitim PR-AUC 1,000 (ezber) |
| 8 | 2026-12-05 | 03_modeller | rastgele 70/15/15 | 17 sütun | DecisionTreeClassifier | max_depth = 2, 3, 4, 5, 6, 8, 12, None (tek değişiklik) | — | 0,382–0,682 | — | En iyi derinlik 4–5 (0,682); sınırsızda 0,382 |
| 9 | 2026-12-05 | 04_deneyler | rastgele 70/15/15 (ayar: eğitimde 5 katlı CV) | 17 sütun | RandomForestClassifier (GridSearchCV) | n_estimators=200; min_samples_leaf ∈ {1, 5, 10, 20, 40}, max_features ∈ {sqrt, 0.3, 0.5} → en iyi 10 / 0.3 | 0,270 | 0,749 | 0,674 | CV PR-AUC 0,757 ± 0,008; varsayılan RF 0,724'tü |
| 10 | 2026-12-05 | 04_deneyler (Deney 1) | rastgele 70/15/15 | 17 sütun (PageValues ile) | RandomForestClassifier | n_estimators=200, min_samples_leaf=10, max_features=0.3 | 0,270 | 0,749 | 0,674 | Önemin %59'u PageValues'ta |
| 11 | 2026-12-05 | 04_deneyler (Deney 1) | rastgele 70/15/15 | 16 sütun (PageValues YOK, tek değişiklik) | RandomForestClassifier | aynı | 0,307 | 0,399 | 0,435 | Kuralın (0,475 / 0,655) bile gerisinde; yerini ExitRates ve ürün süresi aldı |
| 12 | 2026-12-05 | 04_deneyler (Deney 1) | rastgele 70/15/15 | 17 sütun (PageValues ile) | LogisticRegression | class_weight="balanced" | 0,609 | 0,683 | 0,648 | |
| 13 | 2026-12-05 | 04_deneyler (Deney 1) | rastgele 70/15/15 | 16 sütun (PageValues YOK) | LogisticRegression | class_weight="balanced" | 0,586 | 0,323 | 0,410 | |
| 14 | 2026-12-05 | 04_deneyler (Deney 2) | rastgele 70/15/15 | 16 sütun (Month YOK) | RandomForestClassifier | n_estimators=200, min_samples_leaf=10, max_features=0.3 | 0,192 | 0,721 | 0,671 | Şans 0,156 → PR-AUC/şans 4,62 |
| 15 | 2026-12-05 | 04_deneyler (Deney 2) | zaman: Şub–Ağu → Eyl–Eki (tek değişiklik) | 16 sütun (Month YOK) | RandomForestClassifier | aynı | 0,319 | 0,729 | 0,692 | Şans 0,202 → PR-AUC/şans 3,61; val küçük (997) |
| 16 | 2026-12-05 | 04_deneyler (Deney 2) | rastgele 70/15/15 | 16 sütun (Month YOK) | LogisticRegression | class_weight="balanced" | 0,475 | 0,670 | 0,641 | PR-AUC/şans 4,29 |
| 17 | 2026-12-05 | 04_deneyler (Deney 2) | zaman: Şub–Ağu → Eyl–Eki | 16 sütun (Month YOK) | LogisticRegression | class_weight="balanced" | 0,654 | 0,624 | 0,649 | PR-AUC/şans 3,09; LR zamanda RF'den çok geriliyor |
| 18 | 2026-12-05 | 04_deneyler (Deney 2) | zaman: Şub–Ağu → Eyl–Eki | PageValues | Kural: PageValues > 0 | — | — | 0,461 | 0,635 | Rastgele bölmede 0,475 / 0,655 |
| 19 | 2026-12-05 | 05_hata_analizi | rastgele 70/15/15 | 17 sütun | RandomForestClassifier (final, 04) | config.FINAL_RF_PARAMS | 0,270 | 0,749 | 0,674 | Hata analizi: 143 FP, 68 FN; PV = 0 olan 59 alıcının 4'ü yakalandı; FN'lerin 43'ü Kasım |
| 20 | 2026-12-05 | 05_hata_analizi | rastgele 70/15/15 | 17 sütun | RandomForestClassifier | + class_weight="balanced_subsample" (tek değişiklik) | 0,701 | 0,742 | 0,685 | BAŞARISIZ: PV = 0 grubunda yakalanan alıcı 4 → 0; model değiştirilmedi |

## Test seti (06_final_test, bir kez)
Seçimler 04_deneyler Adım 4'te sabitlendi (`src/config.py` → `FINAL_...`). Model eğitim + doğrulama ile yeniden eğitildi. Bu sonuçlara bakıp hiçbir seçim değiştirilmedi.

| # | Tarih | Bölme | Özellikler | Model | Eşik | PR-AUC (test) | F1 (test) | Precision | Recall | Not |
|---|---|---|---|---|---|---|---|---|---|---|
| T1 | 2026-12-05 | rastgele (eğitim+doğrulama → test, 1.831) | 17 sütun | RF (ana model) | 0,270 | 0,742 | 0,676 | 0,596 | 0,780 | Doğrulama 0,749 / 0,674 ile tutarlı |
| T2 | 2026-12-05 | rastgele | PageValues | Kural: PageValues > 0 | — | 0,483 | 0,662 | 0,561 | 0,808 | |
| T3 | 2026-12-05 | rastgele | — | Herkese "almaz" | — | 0,156 | 0,000 | 0,000 | 0,000 | Accuracy 0,844 |
| T4 | 2026-12-05 | rastgele | 16 sütun (PageValues YOK) | RF | 0,307 | 0,377 | 0,388 | 0,412 | 0,367 | Sızıntı deneyi testte de geçerli |
| T5 | 2026-12-05 | zaman: Şub–Eki → Kas–Ara (4.688) | 16 sütun (Month YOK) | RF | 0,319 | 0,674 | 0,598 | 0,668 | 0,542 | PV = 0 olan 285 alıcının hiçbiri yakalanmadı |
| T6 | 2026-12-05 | zaman: Şub–Eki → Kas–Ara | PageValues | Kural: PageValues > 0 | — | 0,498 | 0,659 | 0,617 | 0,708 | Zaman testinde F1'de RF'yi geçti |
