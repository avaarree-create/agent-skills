# Ambition — Sürüm Arşivi

Bu klasör `ambition` skill'inin tarihsel sürümlerini salt-okunur arşiv olarak saklar. Canlı sürüm kökteki [`skills/ambition/`](../../skills/ambition/SKILL.md) klasöründedir.

| Sürüm | Tarih | Temel mimari | Neden değişti? |
|---|---|---|---|
| [`v1.0`](v1.0/SKILL.md) | 2026-11-25 | Otomatik tetikli, 10 adımlı derinlik/menzil akışı ve sohbet kartı | Onay beklemeden işe giriyor, her çağrıda genişletme adımları yığıyordu. |
| [`v1.5`](v1.5/SKILL.md) | 2026-11-25 | Otomatik tetikli, 5 adım: Anla → Sözleşme → 200 sözcüklü anlaşma bloğu (benzetme + öğrenme satırı) → Uygulama → Toparla | 3 haftada 196 koşu ve 75 düzeltme kaydı birikti: otomatik tetik akışı bozdu; bellek kendi kayıtlarımızın önüne geçti; "aleti çalıştır" yalnız uygulama dosyasında kaldığı için istişarede okunmadı; zorunlu benzetme ve sabit şablon robotik kaldı. |
| [`v2.0`](../../skills/ambition/SKILL.md) | 2026-12-18 | `disable-model-invocation: true` kullanıcı çağrılı istişare merceği; 5 adım + kademeli `references/` (`deney`, `mekanizma`, `sohbet`, `uygulama`, `kayit`); Amdahl/başabaş kalibrasyonu; ortak `ogren.py` | 3 modelli × 2 turlu Blind Council senteziyle sadeleştirildi ve sertleştirildi (129 → 55 satır çekirdek). |
