# Örnek: Nereus T41 (göç çerçevesi)

## Fatih'e giden anlaşma (Adım 3)

> **T41'de verimize bir revizyon düzeni kuracağım.** Kural kitabı değişince kayıtlar yeni revizyona geçecek. Eski hiçbir kayıt kaybolmayacak. Anlamı değişen her madde yakalanacak.
>
> **Bitince göreceğin:** 36 deneme sorusunun önce ve sonra aynı cevabı verdiği bir tablo, ve anlamı değişen maddelerin listesi.
>
> **Karar:** revizyon kayıtları okunur bir liste mi olsun (önerim), kod mu?
>
> Bunu üç şey sağlıyor:
>
> 1. **Her değişiklik numaralı bir kayıt olur.** Çizim revizyon tablosu gibi. Yazılımda bunu Flyway ve Alembic yapar. Bugün kayıtlar ile kural kitabı farklı revizyonda ve bunu fark eden bir kontrol yok. İlk iş bu kontrol.
> 2. **Eski numara silinmez.** Yedek parça kataloğundaki "kalktı, yerine şu" gibi. Biyoloji ontolojileri (OBO Foundry) böyle çalışır. TL'ye verdiğimiz bir cevabın dayanağı aylar sonra da bulunur.
> 3. **Aynı numaraya başka metin bağlanırsa yakalanır.** Öbür sistemler buna bakmaz; bizim farkımız bu. Her maddenin metnini önceki revizyonla karşılaştırırız. Ölçütü OntoClean yönteminden alırız.
>
> *Öğrenme listesine:* Flyway, Alembic, OBO Foundry, OntoClean.

Neden iyi: sonuç önce, tek karar, "senden istenen" yok (Fatih'in yapacağı iş yok), her destekte benzetme + alanın aracı + neden, 3. destekte "bizim farkımız". Yaklaşık 150 sözcük.

## Kötü örnek (Doktora, 2026-11-25; `~/.claude/ambition/duzeltmeler.md`)

"Senden üç karar" başlığı altında altı madde vardı. İlki karar değil istenen işti ("makaleyi paylaş"). 4–6 destekti. Metin ~550 sözcüktü; REFORMS, BTP4↔EXTRA2, RQ, TIK açıklamasız geçti; öğrenme satırı yoktu. Doğrusu: tek **Karar** bloğu, ayrı **Senden istenen** bloğu, "Bunu şu şeyler sağlıyor:" altında en çok üç destek, her özel ad açıklamasıyla, 200 sözcüğün altında.

## Ajanın sözleşmesi (Adım 2, kısaltılmış)

```
İstenen: sürüm eşitliği testi + göç betiği + kopya + git ile geri alma
Önerim: göç anlamı da korusun; kimliği aynı kalıp metni değişen madde yakalansın
Tür: derinlik
Çıta: Flyway/Alembic (numaralı değişmez adım, sağlama toplamlı geçmiş); OBO Foundry (obsolete + replaced_by)
  Aştığımız yer: hiçbiri kimliğin anlamının değiştiğini denetlemiyor
Ekip ve gerilim: veri mühendisi "geri alma tek komut" ↔ ontoloji mühendisi "anlam değişince kimlik değişmeli mi"
  ↔ ölçüm araştırmacısı "altın küme göçle kolay geçer, anlam kaymasını görmez" ↔ TL "dayanak değişirse bize ne olur"
  Hasım: testler geçti ama bir madde sessizce başka metne bağlandı
Ham madde: veri/*.toml, meta tablosu, ontoloji.md, veri/ git geçmişi
  doğruladım: veri/eserler.toml:5 ontoloji "0.2"; docs/ontoloji.md:3 "0.3"; db.py:228 meta yazar
Yeni bilgi: göç işlemlerinin listesi veri/ geçmişinden çıkar; tahmin: beş türden ikisi hiç görülmemiş
Tasarım: 1 değişiklik türlerini say → 2 tek sürüm kaynağı + eşitlik testi → 3 numaralı göç adımları
  → 4 kimlik kalıcılığı → 5 anlam kayması denetimi → 6 0.2→0.3 göçü (her biri bitti ölçütüyle)
Ölçü: altın 36/36 ve 88 alıntı aynı; çözülmeyen eski kimlik 0; gerekçesiz anlam kayması 0; hakem T42 kapısı
Kararlar: K1 göç adımları TOML listesi (öneri)
Çerçeve dışı: gemi_tipi ve terim göçü (T28); RDF dışa aktarım
```
