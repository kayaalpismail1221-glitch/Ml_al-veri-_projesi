# Online Alışveriş Sitelerinde Ziyaretçinin Satın Alma Niyetinin Tahmini

> Bir e-ticaret sitesine giren ziyaretçinin oturumu **alışverişle bitecek mi?**
> Bu projede bu soruyu, ziyaretçinin sitede gezinme davranışından makine öğrenmesiyle tahmin ediyoruz.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Lab-F37626?logo=jupyter&logoColor=white)
![Veri lisansı](https://img.shields.io/badge/veri-CC%20BY%204.0-lightgrey)

**Ders:** Makine Öğrenmesine Giriş, dönem projesi (2026)

## Proje ekibi
| | |
|---|---|
| **İsmail Kayaalp** | [@kayaalpismail1221-glitch](https://github.com/kayaalpismail1221-glitch) |
| **Ahmet Sadri Akıllı** | [@asadriakll](https://github.com/asadriakll) |

---

## Proje nedir?
İnsanlar bir alışveriş sitesine girer, ürün sayfalarını gezer, bazı sayfalarda uzun süre kalır. Bazıları ödeme yapar, çoğu ise hiçbir şey almadan çıkar. Bu proje, bir oturumun **alışverişle bitip bitmeyeceğini** o oturumdaki davranışa bakarak tahmin eden bir model geliştiriyor:

- kaç ürün, bilgi ve hesap sayfası gezildiği ve bu sayfalarda ne kadar kalındığı,
- sayfaların hemen çıkma (bounce) ve çıkış (exit) oranları,
- ziyaretin ayı, özel günlere yakınlığı, hafta sonu olup olmadığı,
- ziyaretçinin yeni mi yoksa geri dönen bir ziyaretçi mi olduğu.

Makine öğrenmesi açısından bu bir **ikili sınıflandırma** problemi. Hedef değişken `Revenue`: 1 = alışveriş yaptı, 0 = yapmadı.

## Ne işe yarar?
Modelin girdileri (sayfa sayıları, süreler, oranlar) oturum **bittikten sonra** hesaplanmış toplamlar. Bu yüzden model, ziyaretçi sitedeyken değil oturum bittikten sonra kullanılır. Her oturuma bir "alır" olasılığı verir; bu olasılık oturumun alıcılara ne kadar benzediğini gösterir. Bu olasılıkla e-ticaret sitesi şunları yapabilir:

- **Geri çağırma listesi:** Her gece o günün oturumları puanlanır. Alışveriş yapmamış ama alma ihtimali yüksek ziyaretçilere ertesi gün e-posta ya da reklamla indirim gösterilir.
- **Günlük uyarı raporu:** "Alma ihtimali yüksek ama almayan" oturum sayısı her gün izlenir. Bu sayı birden artarsa ödeme sayfasında bir sorun (hata, yavaşlık, kargo ücreti) olabilir.
- **Trafik kaynağı değerlendirmesi:** Hangi reklam ya da kaynağın alma ihtimali yüksek ziyaretçi getirdiği görülür; pazarlama bütçesi buna göre yönlendirilir.
- **Davranışı anlamak:** Hangi gezinme davranışının alışverişle ilişkili olduğunu görmek site tasarımına yol gösterir.

> Öneri formundaki kullanım senaryosu "çıkmak üzere olan ziyaretçiye kampanya göstermek"ti. Değişkenlerin oturum sonu toplamları olduğunu fark edince senaryoyu oturum sonrası kullanıma çevirdik; tahmin problemi, metrikler ve modeller aynı kaldı. Ziyaretçi sitedeyken anlık kampanya için modelin oturum sırasında güncellenen veriyle yeniden eğitilmesi gerekir.

Projenin asıl amacı yalnızca yüksek bir skor almak değil. **Bu skorun gerçek hayatta da geçerli olup olmayacağını dürüstçe sınamak** istiyoruz (bkz. [Özgün katkılarımız](#özgün-katkılarımız)).

---

## Veri
| | |
|---|---|
| **Kaynak** | UCI Machine Learning Repository, [Online Shoppers Purchasing Intention](https://archive.ics.uci.edu/dataset/468) (id = 468) |
| **Boyut** | 12.330 oturum, 17 girdi değişkeni (10 sayısal, 7 kategorik) |
| **Hedef** | `Revenue`: %84,5 alışverişsiz, **%15,5 alışverişli** (dengesiz) |
| **Kapsam** | Bir yıllık dönem, her oturum farklı bir kullanıcıya ait |
| **Lisans** | CC BY 4.0, kişisel bilgi içermez |

Değişkenlerin anlamları, verinin nasıl toplandığı ve sınırlamaları **veri kartında** anlatılıyor: [`data/README.md`](data/README.md).

## Değerlendirme: neden accuracy değil?
Oturumların %84,5'i alışverişsiz bittiği için herkese "almaz" diyen bir model hiçbir şey öğrenmeden **%84,5 accuracy** alır, ama tek bir alıcıyı bile yakalayamaz. Bu yüzden şu metrikleri kullanıyoruz:

| Metrik | Sorduğu soru |
|---|---|
| **PR-AUC** (ana metrik) | Tüm eşiklerde precision–recall dengesi ne kadar iyi? |
| **Precision** | "Alır" dediklerimizin kaçı gerçekten aldı? |
| **Recall** | Gerçek alıcıların kaçını yakaladık? |
| **F1** | Precision ile recall'un dengesi |

Karar eşiği 0,5 kabul edilmiyor. Eşiği **doğrulama setinde** F1'i en yüksek yapacak şekilde seçiyoruz.

## Modeller
| Model | Neden var? |
|---|---|
| **Baseline 1:** herkese "almaz" (`DummyClassifier`) | Alt sınır: hiçbir şey öğrenmeyen model |
| **Baseline 2:** "PageValues > 0 ise alır" kuralı | Alan bilgisine dayalı basit kural; modeller bunu geçmeli |
| **Lojistik Regresyon** | Basit, yorumlanabilir doğrusal model |
| **Karar Ağacı** | Doğrusal olmayan ilişkiler, okunabilir kurallar |
| **Random Forest** | Ağaç topluluğu, genelde en güçlü aday |

Tüm modeller scikit-learn ile kuruluyor; derin öğrenme kullanılmıyor.

## Özgün katkılarımız
**1. PageValues sızıntı deneyi.** Önceki çalışmalarda en güçlü değişken `PageValues` çıkıyor. Ancak Google Analytics'te bir sayfanın "değeri" **alışveriş yapılan oturumlardan** hesaplanıyor. Bu, değişkenin içine hedefin kendisinin sızmış olabileceği anlamına geliyor. Aynı modelleri PageValues ile ve PageValues olmadan eğitip şu soruyu cevaplayacağız: *Model gerçekten davranışı mı öğreniyor, yoksa tek bir şüpheli değişkene mi yaslanıyor?*

**2. Zamana göre bölme.** Rastgele bölmede eğitim ve test aynı aylardan gelir, bu da iyimser bir sonuç verir. Gerçek hayatta model geçmişle eğitilip gelecekte kullanılır. Bu yüzden ayrıca **Şubat–Ağustos ile eğitip, Eylül–Ekim'de doğrulayıp, Kasım–Aralık'ta test** edeceğiz. Böylece modelin zaman içinde ne kadar dayanıklı olduğunu ölçeceğiz.

---

## Sonuçlar
Model seçimi, ayar ve eşik doğrulama setinde yapıldı. Test seti en sonda **bir kez** kullanıldı ([`06_final_test`](notebooks/06_final_test.ipynb)).

| Model (test seti, 1.831 oturum, %15,6 alıcı) | PR-AUC | F1 | Precision | Recall |
|---|---|---|---|---|
| Baseline 1: herkese "almaz" | 0,156 | 0 | 0 | 0 |
| Baseline 2: "PageValues > 0 ise alır" | 0,483 | 0,662 | 0,561 | 0,808 |
| **Random Forest** (ana model, eşik 0,27) | **0,742** | **0,676** | 0,596 | 0,780 |
| Random Forest, PageValues olmadan | 0,377 | 0,388 | 0,412 | 0,367 |

Doğrulama setinde lojistik regresyon 0,683, karar ağacı 0,681, Random Forest 0,724 PR-AUC aldı ([`03_modeller`](notebooks/03_modeller.ipynb)). Random Forest'ın ayarları 5 katlı çapraz doğrulamayla seçildi; doğrulama PR-AUC'u 0,749'a çıktı ([`04_deneyler`](notebooks/04_deneyler.ipynb)). Test sonucu (0,742) doğrulamaya çok yakın.

**Ne bulduk?**
1. **En iyi model Random Forest**, ama F1'de basit "PageValues > 0" kuralını az farkla geçiyor (0,676 / 0,662). Modelin asıl üstünlüğü oturumları alma ihtimaline göre sıralamada (PR-AUC 0,742 / 0,483).
2. **PageValues sızıntı deneyi:** PageValues çıkarılınca test PR-AUC'u 0,742'den 0,377'ye düşüyor. Modelin başarısının büyük kısmı, tahmin anında bilinip bilinmediği belirsiz tek bir değişkenden geliyor.
3. **Zamana göre bölme:** Şubat–Ekim ile eğitilip Kasım–Aralık'ta denenen model hâlâ iyi sıralıyor (PR-AUC 0,674, şansın 3,2 katı), ama önceki aylarda seçilen eşik yeni aylara taşınmıyor: recall 0,54'e düşüyor ve F1'de kural modeli geçiyor (0,659 / 0,598). Rastgele bölme gerçek kullanımı iyimser gösteriyor.
4. **Hata analizi:** Kaçırılan alıcıların %81'inde PageValues = 0 ve çoğu Kasım'da ([`05_hata_analizi`](notebooks/05_hata_analizi.ipynb)). Şubat, Mart ve Mayıs'taki alıcıların hiçbirinde PageValues = 0 değil; Haziran'dan sonra alıcıların %14–38'inde 0. Değişkenin hedefle ilişkisi yıl içinde değişiyor.

![Hata analizi: PageValues = 0 olan alıcılar neredeyse hiç yakalanmıyor, kaçırılan alıcıların çoğu Kasım'da](reports/figures/05_hata_analizi.png)

**Sınırlamalar:** PageValues'un nasıl hesaplandığını bilmiyoruz; gerçek zamanlı bir sistemde kullanılabilirliği belirsiz. Sayfa sayıları ve süreler oturum sonunda hesaplanmış toplamlar; bu yüzden model anlık kampanya için değil, oturum sonrası kullanım için uygun. Veride yıl bilgisi yok ve tek bir siteden geliyor. Zaman bölmesinin doğrulama seti küçük (997 oturum). PageValues = 0 olan alıcıları ayırt edecek bilgi (ör. sepet veya ödeme sayfası) veride yok; sınıf ağırlığıyla iyileştirme denemesi işe yaramadı.

Bütün deneyler: [`reports/deney_gunlugu.md`](reports/deney_gunlugu.md). Grafikler: [`reports/figures/`](reports/figures/).

---

## Nasıl çalışıyoruz?
Her notebook dersteki makine öğrenmesi iş akışını adım adım izler:

```mermaid
flowchart LR
    A[Problem ve metrik] --> B[Veriyi yükle ve incele]
    B --> C[X ve y'yi ayır]
    C --> D[Böl: eğitim / doğrulama / test]
    D --> E[Model oluştur]
    E --> F["fit (sadece eğitim)"]
    F --> G["predict (doğrulama)"]
    G --> H[Değerlendir]
    H --> I[Yorumla, tek şeyi değiştir]
    I --> E
```

Notebook'lardaki her adım dört parçadan oluşuyor:
1. Başlık ve dersteki karşılığı
2. Sözde kod
3. Kısa, yorumlu kod
4. Çıktı ve yorum

`fit()` ve `predict()` hiçbir zaman yardımcı fonksiyonların içine saklanmaz, her zaman notebook'ta açıkça görünür.

**Uyduğumuz kurallar:**
- Test seti yalnızca en sonda, `06_final_test`'te **bir kez** kullanılır. Model seçimi ve ayarı doğrulama setinde yapılır.
- Tekrar eden satırlar **bölmeden önce** silinir.
- Ölçekleme ve one-hot kodlama `Pipeline` içinde, **sadece eğitim verisine** fit edilir.
- `RANDOM_STATE = 42` sabittir ve her deney [`reports/deney_gunlugu.md`](reports/deney_gunlugu.md)'ye kaydedilir.

## İlerleme
| Notebook | Hafta | İçerik | Durum |
|---|---|---|---|
| — | H1–H2 | Literatür, problem tanımı, öneri formu | ✅ |
| [`01_eda`](notebooks/01_eda.ipynb) | H3–H4 | Veri kalitesi, dağılımlar, dengesizlik, aylar, PageValues | ✅ Adım 0–10 tamam |
| [`02_baseline`](notebooks/02_baseline.ipynb) | H5–H6 | Bölmeler, Pipeline, iki baseline, lojistik regresyon | ✅ Adım 0–10 tamam |
| [`03_modeller`](notebooks/03_modeller.ipynb) | H7–H8 | Karar ağacı, Random Forest, 3 modelin karşılaştırılması | ✅ Adım 0–9 tamam |
| [`04_deneyler`](notebooks/04_deneyler.ipynb) | H9–H10 | Hiperparametre, eşik, PageValues ve zaman bölmesi deneyleri | ✅ Adım 0–4 tamam |
| [`05_hata_analizi`](notebooks/05_hata_analizi.ipynb) | H9–H10 | Yanlış tahminler hangi alt gruplarda toplanıyor? | ✅ Adım 0–5 tamam |
| [`06_final_test`](notebooks/06_final_test.ipynb) | H11–H12 | Test setinde tek değerlendirme, sunum | ✅ Adım 0–5 tamam |

Haftalık ayrıntı [`reports/haftalik_ilerleme.md`](reports/haftalik_ilerleme.md)'de. Commit geçmişi her adımın ne zaman yapıldığını gösterir.

## Kurulum ve çalıştırma
```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate      macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
python scripts/download_data.py    # veriyi data/raw/ altına indirir ve doğrular
jupyter lab
```
Notebook'ları sırayla (01 → 06) açın. Her biri "Restart & Run All" ile baştan sona çalışacak şekilde yazılıyor.

## Klasör yapısı
```
data/        veri kartı; ham veri (repoda yok, betikle indirilir) ve işlenmiş veri
docs/        proje öneri formu, ders kriterlerinin özeti
notebooks/   01–06 arası adım adım notebook'lar
src/         ortak kod: ayarlar, temizleme ve bölme, ön işleme, kural baseline'ı, metrikler
scripts/     veri indirme betiği
reports/     deney günlüğü, haftalık ilerleme, figürler
sunum/       final sunumu
```

## Kaynaklar
- Sakar, C., & Kastro, Y. (2018). *Online Shoppers Purchasing Intention Dataset*. UCI Machine Learning Repository. https://doi.org/10.24432/C5F88Q
- Sakar, C. O., Polat, S. O., Katircioglu, M., & Kastro, Y. (2019). Real-time prediction of online shoppers' purchasing intention using multilayer perceptron and LSTM recurrent neural networks. *Neural Computing and Applications*, 31, 6893–6908. https://doi.org/10.1007/s00521-018-3523-0
- Xiong, L., Chen, X., Liang, J., Cao, X., Zhu, P., & Zhao, M. (2024). Tree-based methods for analytics of online shoppers' purchasing intentions. *International Journal of Data Science*, 9(2), 99–122.

---

<sub>Bu proje İsmail Kayaalp ve Ahmet Sadri Akıllı tarafından Makine Öğrenmesine Giriş dersi için hazırlanmıştır. Veri seti CC BY 4.0 lisansıyla kaynak gösterilerek kullanılmıştır.</sub>
