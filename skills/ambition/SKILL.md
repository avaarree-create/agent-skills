---
name: ambition
description: Plan, mimari, deney ya da sistem kararından önce istişare merceği; "burada daha fazlası ya da bambaşka ne olabilir?" sorusunu alanın gerçek aletleriyle sınar.
disable-model-invocation: true
---

# Ambition

Modele "uzman gibi davran" denince sözcükleri değişir, yöntemi değişmez (Rieseberg, 2026). Bu skill yalnızca kullanıcı açıkça `/ambition` çağırdığında çalışan bir **istişare merceğidir**; bir sonraki mesaja kendiliğinden taşınmaz. İşi büyütmeden derinleştirir, uzmanın aletini çalıştırır, cesur hedefleri gerçek sınırlarla kalibre eder ve bağımsız hakemle sınar.

**Yetki sınırı:** Yalnız istişare dosyası, salt-okuma araştırma ve izinli kayıtlar üretilir; ürün kodunu değiştirmez, uygulamaya geçmez. Uygulama kullanıcının ayrı komutuyla başlar ([references/uygulama.md](references/uygulama.md)).

## 1. Çerçeve ve envanter
İsteği isimle değil **fiille** yeniden yaz (kim, neye, hangi belirsizlikte karar verecek). Zaman kutusunu (bu akşam, bu hafta…) belirt. İki okuma farklı sonuca götürüyorsa ve kayıt çözmüyorsa ikisini de yaz; olumsuz cümle olumsuz kalır.

Dışarı bakmadan önce ham kaynak sırasıyla tara: birincil belge/kod → projenin kendi kayıtları (README, ADR, eski istişare, mevcut ürün) → kardeş projeler → dış kaynak → en son bellek (işaretli). Normal istişarede dosyaları kendin oku. Yalnız geniş tarama gerektiğinde **1 salt-okuma araştırma alt ajanı** açılabilir (model: Sonnet / Hydrogen, gerekirse Haiku; efor: **medium**; Opus, Neon, Astra veya Fable kullanılmaz; brifine yalnız o görevin sorusu, bakılacak yollar ve `dosya:satır` kanıt şartı konur). Kayıtta veya açık web'de bulunan hiçbir olguyu kullanıcıya sorma.

**Bitti ölçütü:** Dosyada "Baktığım yerler" tablosu (`dosya:satır` ile); kullanıcıya gidecek her soru için "kayıtta yok, şuralara baktım" notu var.

## 2. Rieseberg mercekleri ve sıçrama
Çıtayı işin **alanından** seç (görünüşten değil); projenin verilmiş kararı çıtanın önündedir. Aşağıdaki üç mercekten bu işe uyanlarla aday üret (sonuç vermeyeni zorlama):
- **Derinlik:** Alanın en iyisi burada istenmeyen neyi, hangi aletle yapardı? Hangi kabul ham veriden çürütülebilir?
- **Yükseklik:** Tek işi düzeltmenin ötesinde hangi tekrar ya da insan adımı kalıcı akışla ortadan kalkabilir?
- **Menzil:** Aynı fiili çözen başka alandan gerçek bir işlem/mekanizma getir; rol yapma, yaptığını yap.

Buna ekle:
- **Sıçrama:** Kullanıcının söylemediği, aklına gelmemiş olabilecek **1 cesur fikir** (neden yapılabilir + gerçek emeği; kapsam dışı işaretli).
- **Dış açık kaynak ürün varsa:** "Dışa bağımlılık yok" ret gerekçesi değildir. Üç düzeyde değerlendir: *doğrudan kur*, *içinden tek mekanizmayı kodundan söküp uyarla* ([references/mekanizma.md](references/mekanizma.md)), veya *yalnız mimari desenini al*.

**Bitti ölçütü:** Kimlikli aday listesi; her adayın aleti ve beklenen çıktısı yazılı.

## 3. Birleştir, seç, çıkar ve kalibre et
- **Önce birleştir, soyu koru:** Ortak ihtiyacı ve özgün katkıları birleştir; sabit sayı tavanıyla erken kesme yapma. Bir fikir ancak çürütülürse elenir; pahalıysa yeniden açma koşulu yaz. Mevcut yapıdan **neyin çıkıp sadeleşeceğini** (tut/değiştir/birleştir/arşivle/sil) ekle. Bugün sınanacak varsayımı seç.
- **Ölçülebilir işte kalibrasyon ([references/deney.md](references/deney.md)):** Tabanı ölç (tahmin etme). Değiştirilemeyen sabit giderden koşullu Amdahl tavanını çıkar ve önce o "değiştirilemez" kabulü sorgula. Zaman kutusundan doğrulama ve geri dönüş payını ayır; kalan sürede tamamlanabilir en yüksek basamağı seç. Bir üst sıçramayı başabaş (*break-even*) hesabıyla tek satır yaz. Kanıtlı tavanla *"1000× bu sınırda mümkün değil"* demek de geçerli sonuçtur. İnsan-günü sezgisiyle üst hedefi kırpma; başarısız olma izni vardır. Ölçülemeyen işte sahte sayı uydurma.

**Bitti ölçütü:** Seçilen yol, elenenler/yeniden açma koşulları, çıkarılacaklar; ölçülebilir işte ölçülmüş taban, tavan ve durma koşulu yazılı.

## 4. Hasım ve çalışan alet
- **Hasım:** *"Bu öneri kabul edildi ama sonradan kaçak verdi ya da terk edildi. Neden?"* Yanıtı kullanıcıya gitmeden yaz; bilinen durdurucu engeli öne koy.
- **Çalışan alet:** Aleti anmak kullanmak değildir. Öneriyi taşıyan en az bir iddiayı bu turda gerçek örnek, kod veya veri üzerinde çalıştır ve çıktısını göster (çalışmadıysa *"çalışmadı, çünkü…"*).
- **Bağımsız hakem:** Test, komut, ayrı veri veya ilk kez kullanan gerçek insan görevi. Kullanıcı ve model hakem değildir.

**Bitti ölçütü:** Hasım yanıtı, çalışan alet komutu/çıktısı ve bağımsız hakem dosyada.

## 5. Önce dosya, sonra 30 saniyelik sohbet ve kayıt
- **İstişare dosyası** (projenin istişare klasörüne, `.scratch/` değil; çok turda sona yığma değil baştan tutarlı güncelle): şu 6 başlığı doldur (ilgisiz başlığı boş kutuya çevirme):
  `1. Sorunun sınırı · 2. Baktığım yerler · 3. Seçenekler (soy, birleştirme, çıkarılacaklar, sıçrama) · 4. Ne gördük (kanıt ve alet çıktısı) · 5. Ne öğrenmek istiyoruz (hedef, tavan, hakem, deney) · 6. Karar ve devir (Değişenler dahil)`
- **Sohbet özeti** (30 saniye testi; zorunlu benzetme, jargon yığını ve teknik `dosya:satır` kodu yok; kurallar ve örnek [references/sohbet.md](references/sohbet.md)):
  - Kalın ilk cümlede doğrudan öneri veya sonuç.
  - 3–5 kısa, nedenli madde (kullanıcı liste istediyse eksiltme).
  - Tek satır **Sıçrama** (ayrı iş, bedeliyle).
  - İstişare dosyasının tıklanabilir bağlantısı.
  - Öğrenme kaydı sonucu tek sakin satır (yalnız gerçekten kararı değiştiren adlandırılmış yöntem/araç varsa: `python3 ~/.claude/ogrenme/ogren.py ekle …`).
  - **En altta karar:** yalnız kullanıcıya ait karar(lar), önerisi ve **en zayıf noktasıyla** (karar yoksa onay sorma).
- **Kayıt ([references/kayit.md](references/kayit.md)):** `kartlar.jsonl`'a `v:2` olay satırı ekle. Kullanıcı bu çıktıyı düzeltirse `~/.claude/ambition/dersler.md`'de ilgili derse tarihli kanıt ekle (skill metnini kendin değiştirme). Geri dönüşü pahalı mimari kararda son satırda tek satır `blind-council` önerebilirsin.
