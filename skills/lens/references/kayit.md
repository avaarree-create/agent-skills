# Kayıt: Katalog, Ortak Öğrenme ve Ders Defteri

## 1. Koşu defteri ve mekanizma kataloğu (`~/.claude/lens/kosular.jsonl`)
Her `lens` koşusu sonunda `~/.claude/lens/kosular.jsonl` sonuna tek satır JSON ekle (klasör yoksa oluştur). Bu dosya aynı zamanda mekanizma kataloğudur: yeni koşuda `rg -i '<kaynak>' ~/.claude/lens/kosular.jsonl` ile eski kayıtları bul.

```json
{"v":1,"tarih":"2026-12-18","proje":"Nereus","giris":"kesifci","kaynak":"owner/repo","sha":"abc1234","durum":"tam","okunan_dosya":7,"okunan_satir":620,"mekanizmalar":[{"ad":"artimli-ayristirici","alt_is":"ui/stream","katman":"K3","hukum":"dis ustun","aktarim":"sok","acik":"K4 yerel girdi testi"}],"rapor":"docs/lens/2026-12-18-repo-konu.md","pas":"dogrudan"}
```

- `giris`: `kesifci` | `hedefli` | `kaynak_bulma`
- `durum`: `tam` | `kismi` | `duvar`
- `pas`: `dogrudan` | `ambition` | `<diger>`
- `okunan_dosya` ve `okunan_satir`: İlk 10 koşuda yumuşak bütçeyi gerçek veriyle kalibre etmek için kaydedilir.

## 2. Ortak kavram ağacı (`~/.claude/ogrenme/ogrenme.toml`)
Yalnız şu 3 şartı birlikte sağlayan, kararı gerçekten değiştiren adlandırılmış yöntem/araç/desen eklenir (proje tamlaması veya günlük sözcük girmez):
1. Gerçek, adlandırılmış yöntem, araç, standart veya tasarım desenidir.
2. Bu sökümde hükmü veya aktarım kararını değiştirmiştir.
3. Tekilleştirmeyi betik yapar; başka bir istişare içinden pasla çalışıyorsan aynı kavramı iki kez ekleme.

```bash
python3 ~/.claude/ogrenme/ogren.py ekle \
  --ad "<kavram>" \
  --dal "<ust/alt>" \
  --ne "<tek cümle tanım>" \
  --proje "<proje>" --skill "lens" --dosya "<rapor yolu>" --kaynak "<url@sha>"
```

Sohbette yalnız yeni ekleme varsa betiğin tek satırlık özetini göster.

## 3. Ders defteri (`~/.claude/lens/dersler.md`)
Kullanıcı `lens` çıktısını düzeltirse (hangi projede olursa olsun):
1. **Kapsam kapısı:** Genel ajan/proje hatasını buraya yazma, ilgili projenin ders defterine yaz.
2. **Tekrar kapısı:** Önce `~/.claude/lens/dersler.md`'yi oku. Mevcut bir derse uyuyorsa yeni başlık açma; `Sınır ve kanıt` satırına tarihli not ekle.
3. Yeni bir `lens` kusuruysa şu 4 satırla ekle:
   - `**Ne zaman:**` tetikleyen durum
   - `**Doğru davranış:**` pozitif hedef
   - `**Neden:**` ne kırıldı
   - `**Sınır ve kanıt:**` istisna + tarih/oturum + bağlı eval vakası + durum (`açık`)
4. **Skill metnini kendin değiştirme.** Kullanıcı onaylayınca 4 kopyayı (`agent-skills/skills/lens`, `~/.claude/skills/lens`, `~/.codex/skills/lens`, `~/.gemini/config/plugins/migrated-settings/skills/lens`) `./scripts/sync.sh` ile eşitle. Bir ders ancak bağlı eval vakası geçip kullanıcı onaylayınca `işlendi` olur.
