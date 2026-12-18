---
name: blind-council
description: Kör Kurul — iki turlu kör bağımsız üretim ve diyalektik çapraz inceleme. Mimari tasarım, kritik karar kıyaslaması veya çok modelli inceleme için; önce çapalama olmadan bağımsız Tur 1, sonra karşılıklı eleştiri Tur 2 ve yakınsama/ıraksama sentezi üretir. Tetik: "blind-council", "kör kurul", "kurula sor", "iki turlu sor", "bağımsız modellere sor", "çapraz eleştiri".
---

# Blind Council — Kör Kurul

Çok modelli tasarım, mimari karar ve kritik inceleme protokolü. Önce birbirinden habersiz görüş toplar (**çapalama yanlılığı** ve **uyma eğilimini** keser), sonra görüşleri çarpıştırıp ortak çekirdeği ve gerçek tercih noktalarını ayırır.

## Ne zaman kullanılır

- Geri dönüşü pahalı mimari veya sistem tasarımı
- Birden fazla geçerli yolun olduğu stratejik karar
- Derin inceleme / kör nokta avı (yöntem, belge, kod mimarisi)

Tek satırlık düzeltme, basit olgu araması veya rutin uygulamada kullanma.

## Adım 0: Panel, izin ve dosya düzeni

Başlamadan önce şunları sabitle:

1. **Konu anahtarı (`<konu>`):** küçük ASCII, alt çizgili (ör. `ssot_lineage`).
2. **Çıktı klasörü:** Depoda istişare klasörü varsa orası (ör. `docs/consultations/`), yoksa görevin çalışma klasörü.
3. **Panel ve izin:** Hangi modellerin hangi eforla katılacağını ve çıktı dosya adlarını kullanıcıya bildir. Depo kuralının açık onay istediği modeller (ör. Fable, Astra) kullanıcı açıkça izin vermeden başlatılmaz.
4. **Dosya adlandırması:**
   - Tur 1: `<konu>_<model>_t1.md`
   - Tur 2: `<konu>_<model>_t2.md`
   - Sentez: `<konu>_sentez.md`

**Bitti ölçütü:** Konu anahtarı, panel listesi, eforlar ve dosya yolları net; gerekli model izinleri alınmış.

## Adım 1: Tur 1 — Kör bağımsız üretim

Amaç: Her modelin kendi özgün analizini çapalama olmadan üretmesi.

1. **Koordinatör kaydı:** Koordinatör kendi Tur 1 tasarımını yapıyorsa, diğer modellerin çıktısını görmeden kendi `<konu>_<model>_t1.md` dosyasını kaydeder.
2. **Simetrik, tarafsız brif:** Tüm panelistlere birebir aynı problem brifini gönder. Brifte yalnız ham problem, somut vaka, incelenecek dosya/kod yolları ve beklenen başlıklar yer alır. Koordinatörün çözümü, gizli bulguları veya yönlendiren önerisi brife girmez.
3. **Körlük, salt-okuma ve yazma sınırı:** Her paneliste açıkça şunu bildir:
   - Diğer `<konu>_*_t1.md` dosyalarını okuma.
   - Yalnız kendi `<konu>_<model>_t1.md` dosyanı yaz; başka dosyaya dokunma, commit atma.
   - Depoda yan etki üreten komutları (kuyruk/durum dosyası yazan kapı komutları vb.) çalıştırma; doğrulamaları salt-okuma betiklerle yap.
   - Her olgu iddiasına `dosya:satır` veya komut çıktısı ekle; bellekten gelen dış yöntemleri açıkça işaretle.
   - Hasım sorusunu yanıtla: *"Bu tasarım kuruldu ama sonradan kaçak verdi ya da terk edildi. Neden?"*
4. **Paralel yürütme:** Panelistleri paralel başlat ve bekle (polling yapma).

**Bitti ölçütü:** Her panelistin `<konu>_<model>_t1.md` dosyası diskte, hedef dışı dosya değişmemiş.

## Adım 2: Tur 2 — Diyalektik çapraz inceleme

Amaç: Tur 1 çıktılarındaki kör noktaları, çelişkileri ve aşırı mühendislik tuzaklarını karşılıklı sınamak.

1. **Taze görev ve odak çatışmalar:** Her panelist için önceki oturumu uzatmak yerine yeni bir çapraz inceleme görevi aç. Tüm `<konu>_*_t1.md` dosya yollarını ve Tur 1'de ortaya çıkan somut mimari çatışma başlıklarını brife koy (panelistler yuvarlak yanıt yerine her çatışmada net pozisyon alır).
2. **Dört zorunlu başlık:** Her panelist bütün Tur 1 dosyalarını okuyup kendi `<konu>_<model>_t2.md` dosyasını yazar:
   - **Kör noktalarım:** Diğer modellerin kanıtla yakalayıp benim kaçırdığım gerçek açıklar veya güçlü fikirler.
   - **İtirazlarım ve aşırı mühendislik:** Diğer tasarımlarda yanlış, kırılgan veya gereksiz ağır bulduğum parçalar (somut gerekçeyle).
   - **Savunduğum özgün parça:** Diğerlerinin söylemediği ama korunması gereken en değerli önerim.
   - **Güncellenmiş çekirdek:** Çapraz inceleme sonrası sadeleşmiş nihai önerim ve kısa karar listesi.
3. **Yazma ve salt-okuma sınırı:** Her panelist yalnız kendi `<konu>_<model>_t2.md` dosyasını yazar; başka dosyaya dokunmaz ve yan etki üreten komut çalıştırmaz.

**Bitti ölçütü:** Her panelistin `<konu>_<model>_t2.md` dosyası diskte.

## Adım 3: Yakınsama / ıraksama sentezi

Koordinatör tüm `_t1.md` ve `_t2.md` dosyalarını okur ve tek bir karar odaklı sentez (`<konu>_sentez.md` + kullanıcı özeti) çıkarır:

1. **Yakınsayan çekirdek:** Modellerin bağımsız olarak aynı noktada buluştuğu yüksek güvenli parçalar.
2. **Benzersiz katkılar:** Yalnız bir modelin kanıtla yakaladığı açıklar veya yaklaşımlar (hangi model buldu).
3. **Çözülen ve açık kalan çatışmalar:** Tur 2'de kapanan ayrışmalar ile hâlâ kullanıcının tercihine kalan karar noktaları (her biri için öneriyle).
4. **Dış hakem ölçütü:** Sentez tasarımın kodlanmadan önce ve sonra neyle sınanacağı (geriye dönük vaka, altın test, ölçüm).

**Bitti ölçütü:** Sentez kaydedilmiş; kullanıcıya kısa yakınsama/ıraksama özeti ve net karar seçenekleri sunulmuş.

## Bu skill'i düzeltmek ve yenilemek

Skill kullanıldıkça yeni pürüz veya daha iyi bir yöntem görülürse, hangi projede olursan ol:

1. **Gözlemi kaydet:** Projede `docs/blind_council/duzeltmeler.md` varsa oraya, yoksa `~/.claude/blind-council/duzeltmeler.md` dosyasının sonuna satır ekle: `tarih · proje · oturum · gözlem (ne oldu) · hangi adım tutmadı · önerilen değişiklik · durum (açık / işlendi)`.
2. **Onayla güncelle:** Skill metnini değiştirmek kullanıcının kararıdır. Kullanıcı "yaz" ya da "güncelle" deyince `SKILL.md`'yi değiştir, varsa ortak kopyasını (`~/.claude/skills/blind-council/`) eşitle ve `duzeltmeler.md` satırını `işlendi (tarih)` yap.

## Koşu defteri

Her `blind-council` koşusunun sonunda tek satır JSON ekle: projede `docs/blind_council/` varsa `docs/blind_council/kosular.jsonl`, yoksa `~/.claude/blind-council/kosular.jsonl`.

Alanlar:
- `tarih`, `proje`, `konu`, `panel` (model + efor listesi);
- `t1_dosyalari`, `t2_dosyalari`, `sentez`;
- `yakinsayan`, `cozulen_catisma`, `acik_karar`, `benzersiz_bulgular`;
- `yan_etki` (varsa), `ders` (skill için öğrenilen iyileştirme, yoksa boş).
