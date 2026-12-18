# Kayıt: Ortak Öğrenme, Kartlar ve Ders Defteri

## 1. Ortak öğrenme listesi (`~/.claude/ogrenme/ogrenme.toml`)
`ambition`, `blind-council` ve gelecekteki `teach` deposu için tek kavram ağacıdır. Elle düzenlenebilir ama ajanlar **her zaman** `~/.claude/ogrenme/ogren.py` ile yazar.

**Giriş filtresi (jargon çöpünü keser):** Bir kavram ancak üç şartı birlikte sağlıyorsa eklenir:
1. Gerçek, adlandırılmış bir yöntem, araç, standart veya zihinsel modeldir (günlük sözcük, proje kısaltması veya uydurma tamlama girmez).
2. Bu istişarede gerçekten bir kararı veya çıktıyı değiştirmiştir.
3. Tekilleştirmeyi betik yapar (`ekle` zaten kayıtlıysa yalnız `gorulme` ekler, benzer kimlikte yalnız uyarı verir).

Komut:
```bash
python3 ~/.claude/ogrenme/ogren.py ekle \
  --id "obo-foundry" \
  --ad "OBO Foundry" \
  --dal "ontoloji/surumleme" \
  --ne "Eski kimlikleri silmeden yerine geçen kavrama bağlayan ontoloji standardı." \
  --proje "Nereus" --skill "ambition" --dosya "docs/istisare/..."
```
Sohbete yalnızca betiğin tek satırlık özetini koy (yeni ekleme yoksa yazma).

## 2. Koşu kartları (`kartlar.jsonl`, olay modeli `v:2`)
Projede `docs/ambition/` varsa `docs/ambition/kartlar.jsonl`, yoksa `~/.claude/ambition/kartlar.jsonl` sonuna tek satır JSON eklenir:
```json
{"v":2,"id":"2026-12-18-konu","olay":"istisare","tarih":"2026-12-18","proje":"Nereus","eksen":["derinlik"],"urun":"docs/istisare/...","yoklama":"<çalışan alet>","kanit":"<komut/yol>","sonuc":"olculmedi"}
```
İstişare sonrasında uygulama ve gerçek ölçüm yapılırsa aynı `id` ile `"olay":"sonuc"` satırı eklenir.

## 3. Bu skill'in ders defteri (`~/.claude/ambition/dersler.md`)
Kullanıcı bu skill'in çıktısını düzeltirse (hangi projede olursa olsun):
1. Önce **kapsam kapısı:** Hata `ambition` dışındaki genel bir ajan/proje hatasıysa buraya yazma, ilgili projenin açık uç/ders defterine yaz.
2. **Tekrar kapısı:** Önce `~/.claude/ambition/dersler.md`'yi oku. Mevcut bir derse uyuyorsa yeni başlık açma; o dersin `Kanıt` satırına tarihli kısa not ekle.
3. Yalnız mevcut hiçbir derse uymayan yeni bir skill kusuruysa şu 4 satırlı biçimde yeni başlık ekle:
   - `**Ne zaman:**` tetikleyen durum
   - `**Doğru davranış:**` pozitif hedef
   - `**Neden:**` ne kırıldı
   - `**Sınır ve kanıt:**` istisna + tarih/oturum + bağlı eval vakası + durum (`açık`)
4. **Skill metnini kendin değiştirme.** Skill değişikliği kullanıcının kararıdır. Kullanıcı "yaz" deyince 4 kopyayı (`~/.claude/skills/ambition`, `depo kopyası`, `~/.codex/skills/ambition`, `~/.gemini/config/plugins/migrated-settings/skills/ambition`) eşitle, Nereus'ta ADR yaz. Bir ders ancak bağlı eval vakası geçip kullanıcı onaylayınca `işlendi` durumuna geçer.
