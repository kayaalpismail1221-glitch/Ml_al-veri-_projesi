# Sunum Taslağı: Slayt Slayt

Akış `sunum/README.md`'deki plana göre. Her slaytta: **ne yazacak**, **hangi grafik**, **ne anlatılacak** (konuşma notu).
Sayılar notebook çıktılarından ve [`reports/deney_gunlugu.md`](../reports/deney_gunlugu.md)'den alındı. Grafikler: [`reports/figures/`](../reports/figures/).

---

## Slayt 1: Başlık
**Online Alışveriş Sitelerinde Ziyaretçinin Satın Alma Niyetinin Tahmini**
İsmail Kayaalp, Ahmet Sadri Akıllı · Makine Öğrenmesine Giriş, 2026

> **Konuşma notu:** Bir oturumun alışverişle bitip bitmeyeceğini gezinme davranışından tahmin ediyoruz. Asıl derdimiz yüksek skor değil, skorun gerçek hayatta geçerli olup olmadığını sınamak.

---

## Slayt 2: Problem (Problem tanımı %15)
- **Görev:** İkili sınıflandırma. Hedef `Revenue` (1 = alışveriş yaptı).
- **Kullanım (oturum bittikten sonra):** Her gece oturumlar puanlanır; alışveriş yapmamış ama "alır" olasılığı yüksek ziyaretçilere ertesi gün e-posta veya reklamla kampanya gösterilir. Ayrıca günlük uyarı raporu ve trafik kaynağı değerlendirmesi.
- **Hangi hata pahalı?** Yanlış negatif (alıcıyı kaçırmak) daha pahalı; ama gerçek maliyetleri bilmediğimiz için eşiği F1 ile seçtik.
- **Metrik:** PR-AUC (ana), F1, precision, recall. Accuracy tek başına yok.

> **Konuşma notu:** Öneri formunda senaryo "çıkmak üzere olan ziyaretçiye kampanya"ydı. Değişkenlerin oturum sonu toplamları olduğunu fark edince oturum sonrası kullanıma çevirdik; tahmin problemi aynı kaldı. Anlık kampanya için oturum içi veriyle yeniden eğitim gerekir. Accuracy'yi neden kullanmadığımızı bir sonraki slaytta gösteriyoruz.

---

## Slayt 3: Veri ve accuracy tuzağı
- UCI "Online Shoppers Purchasing Intention" (id 468), CC BY 4.0, Google Analytics kayıtları.
- 12.330 oturum → 125 tekrar bölmeden önce silindi → **12.205 oturum**, 17 girdi (10 sayısal, 7 kategorik).
- **%15,6 alıcı:** Herkese "almaz" diyen model **%84,4 accuracy** alıyor ama hiç alıcı yakalamıyor.

**Grafik:** `01_hedef_dagilimi.png`

> **Konuşma notu:** Bu yüzden ana metrik PR-AUC; hiçbir şey öğrenmeyen modelin PR-AUC'u alışveriş oranına (0,156) eşit.

---

## Slayt 4: EDA bulgusu 1: PageValues (EDA %20)
- Oturumların %77,9'unda PageValues = 0. Bu oturumlarda alışveriş oranı %3,9; PageValues > 0 olanlarda %56,3.
- Revenue ile korelasyonu 0,49; ikinci en güçlü değişkenin (ExitRates, −0,21) iki katından fazla.
- **Şüphe:** Google Analytics'te sayfa değeri alışveriş yapılan oturumlardan hesaplanıyor → sızıntı olabilir.

**Grafik:** `01_pagevalues.png`

---

## Slayt 5: EDA bulgusu 2: aylar ve dağılım kayması
- Alışveriş oranı Şubat'ta %1,6, Kasım'da %25,4. Ocak ve Nisan veride yok.
- Zaman bölmesi: eğitim (Şub–Ağu) %11,2, doğrulama (Eyl–Eki) %20,2, test (Kas–Ara) %20,8 alıcı.

**Grafik:** `01_aylar.png`

> **Konuşma notu:** Bu iki bulgu projenin iki özgün deneyinin çıkış noktası.

---

## Slayt 6: Yöntem
- Slayttaki iş akışı: veri → X, y → **böl (ön işlemeden önce)** → model → `fit` (eğitim) → `predict` (doğrulama) → metrik → yorum.
- **İki bölme:** rastgele tabakalı %70 / %15 / %15 ve zamana göre (Şub–Ağu / Eyl–Eki / Kas–Ara).
- Ölçekleme ve one-hot `Pipeline` içinde, sadece eğitime fit. `RANDOM_STATE = 42`.
- Eşik her model için doğrulama setinde F1'e göre seçildi. Test seti sadece en sonda, bir kez.

---

## Slayt 7: Baseline'lar ve 3 model (Modeller %25)
Doğrulama seti (1.831 oturum, 286 alıcı):

| Model | PR-AUC | F1 |
|---|---|---|
| Herkese "almaz" | 0,156 | 0 |
| Kural: PageValues > 0 ise alır | 0,475 | 0,655 |
| Lojistik regresyon (balanced) | 0,683 | 0,648 |
| Karar ağacı (derinlik 5) | 0,681 | 0,681 |
| Random Forest (200 ağaç) | **0,724** | 0,661 |

**Grafik:** `03_pr_modeller.png`

> **Konuşma notu:** Üç model de PR-AUC'ta kuralı açık farkla geçiyor; ama F1'de kural çok yakın. Basit kural ciddi bir rakip (slayt 39).

---

## Slayt 8: Aşırı öğrenme ve hiperparametre ayarı
- Karar ağacında derinlik arttıkça eğitim skoru 1,0'a çıkıyor, doğrulama 4–5'ten sonra düşüyor (sınırsızda 0,382).
- Random Forest varsayılan ayarlarla eğitimi ezberliyor (eğitim 1,000, doğrulama 0,724).
- GridSearchCV (sadece eğitimde, 5 kat): `min_samples_leaf=10`, `max_features=0.3` → doğrulama PR-AUC **0,749**, F1 0,674.

**Grafik:** `03_derinlik.png`

---

## Slayt 9: Deney 1: PageValues sızıntısı
- Tek değişiklik: PageValues çıkarıldı.
- Random Forest PR-AUC **0,749 → 0,399**, F1 0,674 → 0,435. Lojistik regresyon 0,683 → 0,323.
- PageValues'suz model tek satırlık kuralın bile gerisinde. Önemin %59'u tek bu değişkende.

**Grafik:** `04_pagevalues_deneyi.png`

> **Konuşma notu:** Model büyük ölçüde tek bir şüpheli değişkene yaslanıyor. Bu yüzden testte iki sonucu da raporlamaya testten önce karar verdik.

---

## Slayt 10: Deney 2: rastgele bölme / zamana göre bölme
- Tek değişiklik: bölme (iki tarafta da `Month` yok).
- RF PR-AUC 0,721 → 0,729 gibi görünüyor; ama şans seviyesi 0,156 → 0,202. **PR-AUC / şans: 4,62 → 3,61.**
- Lojistik regresyon zamana karşı daha kırılgan (0,670 → 0,624).

**Grafik:** `04_zaman_deneyi.png`

> **Konuşma notu:** Bölmeler arasında alışveriş oranı farklıysa PR-AUC'ları şans seviyesiyle birlikte okumak gerekiyor.

---

## Slayt 11: Hata analizi (zorunlu slayt, slayt 50)
- Doğrulamada 143 yanlış alarm, 68 kaçırılan alıcı.
- **PageValues > 0 olan alıcıların %94'ü yakalanıyor, PageValues = 0 olanların sadece %7'si** (59'dan 4).
- Kaçırılan alıcıların %81'inde PageValues = 0; 68'in 43'ü Kasım'da.
- **Neden?** Şubat, Mart, Mayıs'taki 396 alıcının hiçbirinde PageValues = 0 değil; Haziran'dan sonra %14–38'inde 0. Model "PageValues = 0 ise almaz" kuralını öğreniyor.
- İyileştirme denemesi (`class_weight="balanced_subsample"`) işe yaramadı: yakalanan PV = 0 alıcı 4 → 0. Model değiştirilmedi.

**Grafik:** `05_hata_analizi.png`

---

## Slayt 12: Test setinde tek değerlendirme (Değerlendirme %20)
| Test seti | PR-AUC | F1 | Recall |
|---|---|---|---|
| **RF, rastgele bölme (ana model)** | **0,742** | **0,676** | 0,780 |
| Kural: PageValues > 0 | 0,483 | 0,662 | 0,808 |
| RF, PageValues olmadan | 0,377 | 0,388 | 0,367 |
| RF, zaman bölmesi (Şub–Eki → Kas–Ara) | 0,674 | 0,598 | 0,542 |
| Kural, zaman bölmesi | 0,498 | 0,659 | 0,708 |

**Grafik:** `06_karisiklik_test.png` (286 alıcının 223'ü yakalandı, 151 yanlış alarm) ve/veya `06_pr_test.png`

> **Konuşma notu:** Rastgele bölmede test doğrulamayla neredeyse aynı (0,742 / 0,749). Ama gerçekçi zaman senaryosunda eşik yeni aylara taşınmadı: Kas–Ara'daki PageValues = 0 olan 285 alıcının hiçbiri yakalanmadı ve F1'de kural modeli geçti.

---

## Slayt 13: Sınırlamalar ve sonuç
- **Sonuç 1:** Random Forest en iyi model (test PR-AUC 0,742), ama F1'de basit kuralı az farkla geçiyor.
- **Sonuç 2:** Başarının büyük kısmı PageValues'tan geliyor; bu değişkenin tahmin anında bilinip bilinmediği belirsiz.
- **Sonuç 3:** Rastgele bölme iyimser. Gerçek kullanımda model ve eşik yeni verilerle düzenli güncellenmeli.
- **Sınırlamalar:** Tek site, yıl bilgisi yok, oturum sonu toplamları, küçük zaman doğrulama seti, PageValues'un hesaplanma şekli bilinmiyor.
- **Benzer çalışma:** GitHub'da PageValues'lu / PageValues'suz karşılaştırma yapan bir çalışma var (Alikhalili56/shopper-intent-api). Bizim eklediklerimiz: zamana göre bölme, kural baseline'ı ve PageValues'un aylara göre değişen ilişkisini gösteren hata analizi.

---

## Hazırlık notları
- Sunum süresini hocaya sorun; 13 slayt yaklaşık 10–12 dakika eder.
- Kim hangi slaytı anlatacak: ……
- Hoca slayt 60'taki soruları sorabilir: cevaplar `02_baseline` ve `03_modeller`'in sonundaki tablolarda.
