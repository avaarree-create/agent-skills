# Rapor ve 30 Saniyelik Sohbet Özeti

## 1. Kalıcı rapor yerleşimi ve başlıkları
- **Yerleşim:** Aktif projede `docs/lens/` varsa oraya, yoksa mevcut istişare klasörüne (`docs/istisare/` veya `docs/consultations/`), proje dışındaysan `~/.claude/lens/raporlar/` altına kaydet.
- **Dosya adı:** `YYYY-AA-GG-<kaynak>-<konu>.md` (başka bir istişare içinden pasla çağrıldıysa aynı klasörde `lens-<konu>.md`).
- **7 başlık** (ilgisiz başlığı boş kutu yapma):
  1. **Giriş ve kapsam:** Giriş yolu, tek cümle soru, yerel kapsam, defter isabeti.
  2. **Baktığım yerler:** Kaynak `URL@sha` (veya erişim/duvar durumu), okunan dosya/satır sayısı, taranan yerel sınır.
  3. **Söküm (K1–K4):** Aday mekanizmalar (seçilen + yeniden açma koşuluyla ertelenenler), `Durduğum katman` satırı, sıcak yol (`dosya:satır`), korunan değişmezler, kanıt türü (`belge`/`kod`/`canlı`/`ekran`).
  4. **Ayrıştırıcı kıyas ve aktarım:** Ortak örnek + ayrıştırıcı ikinci girdi, ilgili eksenlerde 4 değerli hüküm (`dış üstün · yerel üstün · bu örnekte eşit · belirsiz`), seçilen aktarım (*kur / tek parça sök / desen al*), en küçük yerel karşılık, somut uyarlama işi, alınmayacak şişkinlik.
  5. **Çapraz proje fırsatları:** Yalnız gerçek fiil eşleşmesi doğrulanmış 1–3 kardeş alt-iş (yoksa taranan sınırı yazıp kapat).
  6. **Hasım:** Kırılma / bakım yükü / terk edilme senaryosu.
  7. **Devir ve açık noktalar:** Eksik erişim malzemesi veya K4 deneyi; sıradaki adım önerisi (`grilling` / `to-spec` / `ambition` / bir alt katmana inme).

## 2. 30 saniyelik sohbet özeti (bağımsız koşu)
Sohbet özeti raporun kopyası değil, 30 saniyede taranan sade insan metnidir (teknik `dosya:satır` yığını ve açıklamasız jargon raporda kalır; zorunlu Sıçrama satırı yoktur).

- **İlk cümle kalın:** Doğrudan hüküm (neyi, hangi alt-işe, hangi düzeyde alalım veya neden durduk).
- **Odak satırı:** `Odak: K<n>` — neden burada duruldu; bir alt katmana inilirse ne netleşir.
- **3–5 kısa, nedenli madde:** Ayrıştırıcı fark, en küçük yerel karşılık, alınmayacak şişkinlik ve hasım uyarısı.
- **Çapraz proje satırı (yalnız gerçek isabet varsa):** Hangi kardeş projenin hangi alt-işine dokunduğu tek satır.
- **Bağlantı ve öğrenme:** Raporun tıklanabilir bağlantısı; yeni kavram eklendiyse tek sakin satır (`ogren.py` çıktısı).
- **En altta tek karar:** Yalnız kullanıcıya ait karar veya istenen erişim malzemesi (en zayıf noktasıyla; karar yoksa onay sorma).

### İyi örnek
> **OpenUI'ın şema-güdümlü akış ayrıştırıcısını tek parça olarak kodundan söküp Nereus'un cevap arayüzüne alalım; geri kalan bileşen kütüphanesini almayalım.**
> **Odak: K3 (sıcak yol kodu)** — çekirdek ayrıştırıcı ve testleri okundu; K4'e inip bizim uzun tablolu bir yanıtımızda çalıştırmak için izninle geçici klonda test edebilirim.
>
> - **Ayrıştırıcı fark:** Kısa düz metinde iki sistem eşit; akış ortasında yarım kalan JSON bileşende OpenUI son geçerli düğümü koruyor, bizim arayüz tüm kartı boşaltıyor.
> - **En küçük karşılık:** ~120 satırlık artımlı ayrıştırıcı + tek hata kurtarma kuralı; tema sistemi ve React sarıcıları dışarıda kalıyor.
> - **Hasım uyarısı:** Kaynak şema sürümü değişince sessiz alan kayması riski var; yerel altın testle kilitlenmeli.
> - **Çapraz proje fırsatı:** Aynı artımlı kart akışı Mimir'in canlı not önizleme katmanındaki kırpmayı da çözer.
>
> 📄 [Tam söküm ve kod kanıtları](docs/lens/2026-12-18-openui-streaming-parser.md)
> *Öğrenme listesine eklendi: Incremental JSON Recovery.*
>
> **Karar:** Bu parça için doğrudan `to-spec` çıkaralım mı, yoksa önce izninle K4'te bizim 3 zorlu cevabımızda deneyelim mi? **Önerim: önce K4 deneyi** *(en zayıf noktası: 10 dk ek süre ister, ama yarım-token kenar durumlarını kod yazmadan gösterir)*.
