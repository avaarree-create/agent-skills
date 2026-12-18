---
name: ambition
description: Make a plan, estimate, schedule, measurement or research design, template, subagent brief or recommendation as deep as a field-leading professional would, by requiring the output of the instrument that professional actually runs, not their vocabulary. Use it BEFORE writing any of these, even when the request sounds routine: "plan yaz", "plan çıkar", "tahmin et", "ne yapalım", "şimdi ne yapacağız", "sırada ne var", "tasarla", "öner", "şablon", "brif", "ölç", "dış göz". Also use it whenever the user says "sığ", "düz", "basit", "yüzeysel", "profesyonel değil", "profesyonel ol", "base", "daha hırslı", "ambition" or "derinlik". Skip it only for one-line fixes and bookkeeping.
---

# Ambition

Bu skill, alanın en iyisinin sözcüklerini değil aletlerini kullandırır. Modeller "profesyonel gibi davran" denince dili değiştirir, yöntemi değiştirmez (Rieseberg, "How to be more ambitious", 2026-10). Örnek: planlamacının adlarıyla yazılmış plan (iş paketi, kademeli planlama), ama süreler tek sayı ve takvim yok. Gerçek planlamacı aynı işte geçmiş işlerden süre tahmini, üç nokta tahmin, Monte Carlo ve %50 / %80 tarihleri üretir.

Kural: başarı kriteri, uzmanın aletinin çıktısıyla yazılır. Aleti anmak kullanmak değildir; alet çalışır, çıktısı gösterilir.

## Adımlar

Her adım karta bir satır bırakır (biçim aşağıda). Kart işten önce plan, iş bitince dolu hâliyle yazılır.

1. **Kapı.** Tek satırlık düzeltme ya da defter işi mi? Öyleyse karta "ambition: gerekmez, çünkü …" yaz ve çık. Kapıyı geniş tutma: plan, tahmin, ölçüm, tasarım, şablon ve brif her zaman içeride.

2. **Fiil.** İşi isimsiz yeniden yaz: kim, neye karar verecek, hangi belirsizlikte? "Adım planı" bir isimdir. Fiili şöyle olur: "Fatih'in neyin ne zaman biteceğini ve hangi kararı önce vermesi gerektiğini bilmesini sağlamak." Fiil, hangi alanların katkı verebileceğini gösterir.

3. **Sonuç ve basamak.** Bu çıktıyla hangi karar verilecek? Üç basamaktan hangisindesin:
   - görev;
   - karar (en acil üç karar, lehte ve aleyhte);
   - süreç (yeniden tasarla, kendi geçmişimizde sına, eskisiyle yan yana koştur).

   Bir üst basamak ne ister, bedeli ne? Üst basamağa çıkmak kapsam büyütmektir: önerilir, sessizce yapılmaz.

4. **Fark tablosu.** İki sütun: "alanın en iyisi" ve "benim yapacağım". Dört satır: teslim edilen şey, alet, ham malzeme, hakem.
   - Önce "bunu kim yaptı" diye ara: aynı işi çözmüş kişi, proje ya da standart var mı? Varsa yöntemini ve aletini al.
   - Fark sütunu boş çıkıyorsa alanı tanımıyorsun demektir: bir birincil kaynak oku.

5. **Menzil.** Fiili çözen iki başka alan bul; her birinden bir yöntemi aletiyle getir. Biri hasım olsun, işi çürütmeye çalışan bir meslek. Örnek, ön ölüm incelemesi: "bu plan başarısız oldu, neden?"
   - Rol yapma. "Açığa satıcı gibi yaz" değil, açığa satıcının yaptığı araştırmayı yap.

6. **Kabulü çürüt.** İşin en çok dayandığı kabul hangisi? Onu ham kaynaktan yeniden üretmeyi dene. Sonuç üçünden biri olur: tuttu, tutmadı, denenemedi (neden). Tutmayan ve denenemeyen kabul, varsayımlar tablosuna ve projenin açık uç defterine girer.

7. **Görevi yeniden yaz.** Başarı kriteri üç parça taşır:
   - aletin çıktısı (dosya yolu ya da komut);
   - sayılı ve zor bir çalışma hedefi (ör. 5 sn değil 200 ms);
   - hakemin komutu: dış hakem, tercihen hemen geri bildirim veren bir araç. Modeli kendine hakem yapma.

   Çalışma hedefi eşik değildir; eşiği kullanıcı koyar. Hedef kaçarsa gerçek sayı yazılır; hedefi tutturmak için iş küçültülmez.

8. **Aleti çalıştır.** Önce alet kurulu mu, erişim var mı bak (veri, komut, ortam). Kurulamıyorsa:
   - nedeni yaz;
   - kullanıcıya tek satır istek gönder (alet, ne kazandırır, bedeli);
   - eldeki araçla geçici sürümü kur;
   - farkı "Dışarıda kalan"a yaz.

   Bağımlılık isteyen bir alet yüzünden işi sessizce küçültme.

9. **Tahmin önce, sınama sonra.** Ölçülecek her yeni iddiada tahmini ve karar kuralını sonuçtan önce kayda geçir (projede gözlem defteri varsa oraya). Mümkünse görülmemiş veride tahmin et ve doğrula; bu, uzmanın da bilmediği bilgiyi üretmenin yoludur.

10. **Devret.** Şablon ya da alt ajan brifi yazıyorsan 7. adımın üç parçası brife aynen girer. Dış göz şablonu görmeden okur ve şu soruyu sorar: "alanın en iyisi burada neyi yapardı, burada yok?"

## Kart

Sohbette ve planın başında aynen bu biçimde yaz:

```
Fiil: …
Sonuç ve sonraki karar: …
Uzman → alet → çıktı: <kim> → <alet> → <dosya yolu ya da komut>
Bunu kim yaptı: <kişi, proje, standart ya da "bulunamadı (bakılan: …)">
Ham kaynak: …
Çürütülen kabul: <kabul> → <tuttu | tutmadı | denenemedi>
Hakem: <komut, test adı ya da gözlem noktası>
Çalışma hedefi: <sayı>; gerçekleşen: <sayı>
Dışarıda kalan: <ne, üst seçenek, bedeli>
```

## Kart defteri

Skill'in etkisi kullanıldıkça ölçülür. Her kullanımda karta karşılık gelen bir satırı JSON olarak defterin sonuna ekle:
- projede `docs/ambition/` klasörü varsa `docs/ambition/kartlar.jsonl`;
- yoksa `~/.claude/ambition/kartlar.jsonl`.

Alanlar: `tarih` (YYYY-MM-DD), `proje`, `is`, `urun` (üretilen planın ya da raporun yolu; yoksa boş), `fiil`, `alet`, `alet_cikti` (yol), `hakem`, `calisma_hedefi`, `gerceklesen`, `disarida_kalan`, `kapi` (`gecti` ya da `gerekmez`).

Ürün yolu doğru yazılmalı; ölçüm betiği kartlı ve kartsız ürünleri buradan ayırır.

## Önce ve sonra

**Önce (2026-11-25, Nereus):**
- Yedi adım planı planlamacının sözcükleriyle yazıldı: iş paketi, kademeli planlama, iştah.
- Süreler tek sayıydı, takvim yoktu.
- Şablonla denetleyen hakem bunu görmedi.

**Sonra:**
- Kendi geçmişimizden oran: plan toplamı / iştah, ortanca 1,375.
- Her işe üç nokta tahmin, PERT dağılımıyla.
- Bağımlılık grafiği üzerinde 3.000 koşuluk Monte Carlo.
- Kilometre taşları için %50 ve %80 tarihleri.
- Kararlar, bir haftalık gecikmenin bitişi kaç gün kaydırdığına göre sıralandı.
- Tahminin tuttuğunu ölçen iki gözlem noktası, sonuçtan önce kayda geçti.

Her kaçak buraya bir örnek ekler.
