# Sohbet Özeti: 30 Saniye Testi ve Örnekler

Sohbet özeti, istişare dosyasının kopyası değil; kullanıcının 30 saniyede dikey tarayıp ne önerdiğini, nedenini, bedelini ve kararını anlayacağı sade insan metnidir.

## Kurallar

- **İlk cümle kalın:** Doğrudan öneri ya da sonuç (aynı şeyi ikinci bir başlıkta tekrarlama).
- **3–5 kısa, nedenli madde:** Her biri düz Türkçe tek düşünce + nedeni (kullanıcı belirli bir liste/karar seti istediyse maddeleri eksiltme).
- **Sıçrama:** kullanıcının söylemediği 1 cesur fikir, ayrı satırda, bedeliyle (kapsam dışı).
- **Dosya ve öğrenme satırı:** İstişare dosyasının tıklanabilir bağlantısı; yeni kavram eklendiyse sakin tek satır (`Öğrenme listesine eklendi: …`).
- **En altta karar:** Yalnız kullanıcıya ait karar(lar), önerin ve **en zayıf noktasıyla** (gerekçe ve kullanıcıdan istenen iş karardan ayrı). Karar yoksa onay sorma.
- **Sohbette olmayanlar:** "Senin dünyandan" benzetmeleri, teknik `dosya:satır` kodları, bilet/ADR kodları ve açıklamasız jargon (bunların hepsi istişare dosyasında durur).

## İyi örnek (hibrit, T41 göç çerçevesi)

> **Veri kayıtlarına otomatik sürüm takibi ve gizli anlam-kayması denetimi kuralım.** Kural kitabı güncellendiğinde eski kayıtlar kaybolmadan yeni sürüme geçer; numarası aynı kalıp metni sessizce değişen her madde yakalanır.
>
> - **Bugün ne eksik:** Kayıtlarla kural kitabı farklı sürümlerde durabiliyor ve bunu fark eden hiçbir kontrol yok.
> - **Nasıl çözeceğiz:** Her sürüm değişikliğini numaralı adım hâline getireceğiz (`Flyway` yaklaşımı), eski numaraları silmek yerine *"yerine şu geldi"* diye bağlayacağız (`OBO Foundry` yaklaşımı) ve aynı numaraya başka metin bağlandığında yakalayan otomatik karşılaştırma koyacağız.
> - **Ölçüt ve çıta:** Tüm deneme sorularında 0 düşüş, tüm alıntılarda 0 kopma, gerekçesiz anlam kayması 0.
> - **Aklına gelmemiş olabilecek sıçrama:** Her yeni kural PDF'i geldiğinde değişen maddeleri ve etkilenen deneme sorularını tek komutla çıkaran otomatik fark raporu ekleyebiliriz *(~1 oturumluk ek iş; şimdilik kapsam dışı)*.
>
> 📄 [Tam istişare, dosya kanıtları ve elenenler](docs/istisare/.../t41-goc.md)
> *Öğrenme listesine eklendi: OBO Foundry, OntoClean (Flyway zaten kayıtlı).*
>
> **Karar:** Sürüm adımlarını okunur bir liste (TOML) olarak mı tutalım, yoksa Python kodu olarak mı? **Önerim: okunur liste** *(en zayıf noktası: çok karmaşık veri dönüşümlerinde ileride ek bir küçük betik gerekebilir)*.

## Kötü örnek (kaçınılan v1 kalıbı)

> **Atomik değişiklik paketi kuracağım.** **Bitince göreceğin:** … **Karar:** … Bunu şu şeyler sağlıyor: 1. **Değişiklik etki analizi.** Gemi bakım planındaki iş emri gibi… `eserler.toml:5` sürüm `0.2`… *Öğrenme listesine:* SDV, atomik değişiklik paketi.

Neden kötü: Karar ortada; tekrarlı giriş; zorlama benzetme; sohbette teknik dosya:satır ve açıklamasız jargon; öğrenme listesine proje tamlaması dökülmüş.
