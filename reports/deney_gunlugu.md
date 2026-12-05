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
