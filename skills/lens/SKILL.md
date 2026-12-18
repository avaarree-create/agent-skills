---
name: lens
description: Dış bir repo, ürün, uygulama ya da makaledeki bizden üstün mekanizmaları koduna inerek söküp (teardown) projelerimizin ilgili alt-işiyle aynı girdide kıyaslar. Kullan: belirli bir dış kaynak gösterilip "incele, analiz et, bize ne çıkar" denince; dış bir özelliğin nasıl çalıştığı sorulunca; bir sorunu dışarıda en iyi çözen örnekleri bulup yerel işimizle kıyaslamak istenince; başka bir skill dış kaynak sökümü devrettiğinde. Kütüphane API kullanımı ve kendi kodumuzun incelemesi için değil.
---

# Lens

Dış açık kaynak repo, ürün, uygulama veya makaleyi toptan reddetmeden ve yüzeysel özetlemeden **tek mekanizma** düzeyinde söker, kendi alt-işlerimizle kanıtlı kıyaslar. **Yetki sınırı:** Hedef projenin koduna ve bağımlılıklarına dokunmaz; yalnız salt-okuma analiz ve rapor üretir. K4'te bilgisayara dış repo indirip kod, test veya kurulum çalıştırmadan önce tek satır kullanıcı izni al; geçici klonu iş bitince temizle.

## 1. Giriş, defter ve kısa yerel kapsam
Giriş yolunu sabitle: **Keşifçi** (*"buna bak, bize ne çıkar?"*), **Hedefli** (belirli bir mekanizma) veya **Kaynak bulma** (dış kaynak bilinmiyor: fiil + darboğazla en güçlü 1–3 somut kaynağı gerekçesiyle seç). Yalnız bir link gelip niyet belirsizse tek satırla *"buna lens ile ineyim mi?"* diye sor.

Önce `~/.claude/lens/kosular.jsonl` içinde kaynağı ara: aynı `sha` varsa eski rapordan devam et; farklı `sha` ise sıcak yol farkına bak. Aktif proje varsa amacını ve çalışma sınırını 1 cümlede sabitle (henüz derin yerel tarama yapma).

**Bitti ölçütü:** Giriş yolu, kaynak kimliği, defter isabet durumu ve 1 cümle yerel kapsam yazılı.

## 2. Katmanlı söküm ve cerrahi dilimleme (K1–K4)
| Katman | Ne incelenir? | Ne zaman durulur? |
|---|---|---|
| **K1 Harita** | Dizin ağacı, manifest, doküman/arayüz → parlak aday mekanizmalar | Yalnız kullanıcı K1 istediyse veya derini erişilemezse. Sonuçlar adaydır. |
| **K2 Akış/Sözleşme** | Girdi → durum/veri veya UX geçişleri → çıktı, korunan koşullar | Makale/kapalı üründe doğal tavan; yalnız tasarım/UX deseni yetiyorsa. |
| **K3 Sıcak Yol Kodu** | Giriş noktası + 1–2 test → sonucu değiştiren çekirdek dal (`repo@sha:yol:satır`) | Açık kaynakta varsayılan hedef. |
| **K4 Canlı Sınama** | Kullanıcı izniyle `/tmp/lens-<ad>` içinde bizim küçük girdimizle çalıştırma | Canlı hız/davranış iddiası kanıtlanacaksa; izin yoksa K3'te kal, deneyi tarif et. |

- **İz gerekçeli okuma (60 bin satır koruması):** K1 dışında dizin okuması yapma. Her dosyayı yalnız bir giriş noktası, birim testi veya sembol isabeti gerekçesiyle aç. Yumuşak tavan: mekanizma başına ~15 dosya / ~1500 satır (aşılınca dur, son sembolü ve devam dosyalarını bildir).
- **Asgari taban:** Keşifçide en güçlü **1 aday K3**'e iner (eşitlikte önce yerel kararı değiştiren, sonra uçtan uca izlenebilen; kalan adaylar altta karar sorusu ve yeniden açma koşuluyla bırakılır). Hedeflide **K3 zorunlu**; kaynak bulmada adaylar K1, seçilen K3. Asgarinin altında durmak yalnız kullanıcı ayarı veya erişim duvarıyla mümkündür.
- **Erişim duvarı ve sıfır fren:** Açık yüzeyi doğrudan oku; üyelik/ödeme duvarı arkasında tahmin uydurma, tek satırda somut metin/ekran görüntüsü iste. Lisans yazılmaz; dil/platform farkı fren değil, yalnız seçilen aktarımın uyarlama işidir.

**Bitti ölçütü:** Her mekanizmada `Durduğum katman: K? · Neden · Bir alt katman ne netleştirir`, kanıt türü (`belge` / `kod` / `canlı` / `ekran`) ve korunan değişmezler yazılı.

## 3. Ayrıştırıcı kıyas ("biz zaten yapıyoruz" kilidi)
İnceleme birimi **aynı işi yapan iki davranış**tır. Dış mekanizmayı kendi terimleriyle kaydettikten sonra (yerelde karşılığı olmayan güçlü davranışı da koru) fiiliyle aktif reponun ilgili alt-işlerini kodda doğrula (`yol:satır`).

Ortak başarılı örnekten sonra farkı açığa çıkaran **ayrıştırıcı ikinci girdi** seç. İlgili eksenleri tara (**verim · hız · kolaylık · doğruluk · deneyim/görsel**) ve her ilgili eksende 4 değerli hüküm ver: `dış üstün · yerel üstün · bu örnekte eşit · belirsiz`. Karma sonucu tek puana ezme.
- `bu örnekte eşit` ve `yerel üstün` hükümleri iki tarafta da kanıt ister (yalnız README → `belirsiz`).
- Kararı etkileyen tek `belirsiz` eksen bile *"gerek yok"* sonucunu kapatır.
- Deneyim/görsel ekseninde hüküm için ekran, demo veya canlı koşu şarttır; kod okuması bu eksende hüküm vermez.
- Seçilen aktarım yolunu (**kur · koddan tek parça sök · desen al**), en küçük yerel karşılığı, somut uyarlama işini ve alınmayacak şişkin altyapıyı yaz.

**Bitti ölçütü:** Ayrıştırıcı girdi, iki taraflı kanıt satırları ve en küçük aktarım planı yazılı.

## 4. Çapraz proje keşfi ve hasım
Sabit proje listesi tutma. Çalışma kökü, ek dizinler, proje belgelerinde geçen yollar ve kullanıcının andığı projelere ek olarak, üst klasördeki git repolarının yalnız `README*` ve `CLAUDE.md` dosyalarında mekanizmanın fiiliyle tek bir `rg -il` taraması yap; yalnız gerçek isabet alan 1–3 repoda giriş `yol:satır` doğrula.

- **Hasım:** *"Bu mekanizmayı seçtiğimiz alt-işe taşıdık ama 1 ay sonra bakım yükü çıkardı, gizli kenar durumda patladı ya da terk edildi. Neden?"*
- Büyük repoda yalnız 1 salt-okuma araştırma alt ajanı açılabilir; açmadan model ve efor kullanıcıya yazılır, global model kurallarına uyulur.

**Bitti ölçütü:** Taranan sınır, varsa gerçek çapraz proje eşleşmeleri ve hasım yanıtı yazılı.

## 5. Rapor, 30 saniyelik özet ve kayıt
- Kalıcı rapor ve 30 saniyelik sohbet özeti: [references/rapor.md](references/rapor.md).
- Koşu kataloğu (`kosular.jsonl`), `ogren.py --skill lens` ve ders defteri: [references/kayit.md](references/kayit.md).
- **Başka bir istişare/skill içinden çağrıldıysa:** Ayrı kardeş `lens-<konu>.md` yaz, ana oturuma ≤10 satırlık dönüş özeti ver; kullanıcıya çift sohbet özeti ve çift `ogren.py` kaydı üretme, benimseme kararı verme.
