# Deney, Kalibrasyon ve Hill Climbing

Bu dosyayı yalnız ölçülebilir bir hedef (süre, maliyet, doğruluk, boyut, tıklama sayısı) olduğunda oku. Ölçülemeyen işte sahte sayı uydurma.

## 1. Koşullu tavan (Amdahl) ve başabaş (break-even)

- **Tabanı ölç:** Aynı makine, sürüm, girdi ve test listesiyle eski yolu çalıştır; ham süreleri ve ortancayı kaydet. Tahmini taban diye yazma.
- **Tavanı çıkar:** Toplam süreden değiştirilemeyen sabit gideri ayır (`tavan = toplam / sabit_gider`). Örnek: 2400 sn işte değiştirilemeyen 8 sn başlangıç varsa bu düzende tavan `300×` olur.
- **Önce "değiştirilemez" kabulünü sorgula:** Asıl cesur soru *"bu 8 saniye gerçekten her çağrıda şart mı?"* olur. Hazırlığı dışarı taşıyorsan soğuk başlangıcı, sıcak koşuyu ve toplam oturum maliyetini ayrı göster.
- **Başabaş (break-even) hesabı:** 500× (4,8 sn) yerine 1000× (2,4 sn) çağrı başına 2,4 sn kazandırır; 3 saat ek emek yalnız `10800 / 2,4 = 4500` çağrıda başabaş olur. Yeni bir kullanım açmıyorsa bir üst sıçramayı **"Sonraki sıçrama"** satırına bırak.
- **Dürüst sınır:** Kanıtlı bir tavanla *"1000× bu düzende mümkün değil"* demek geçerli ve tam puanlı bir sonuçtur.

## 2. Zaman kutusu ve durma kuralı

- Önce teslim ufkundan **son doğrulama ve geri dönüş payını** düş; kalan sürede tamamlanabilir en yüksek basamağı aktif hedef yap.
- Süreyi eski insan-günü sezgisiyle değil, projenin kendi ajan koşu kayıtları (`kartlar.jsonl`, git geçmişi, `kosular.csv`) referans sınıfıyla ve aralık olarak ver.
- Başarısız olma izni vardır: hedef tutmazsa gerçek ölçüyü ve kırılması gereken kabulü dürüstçe yaz; hedefi sonradan değiştirme veya kapsamı küçültme.

## 3. Hill Climbing döngüsü (yalnız yetkili uygulama açılınca)

İstişare çağrısında bu döngü kendiliğinden başlamaz; istişare dosyasına uygulanabilir deney planı olarak bırakılır. Kullanıcı ayrıca uygulama komutu verince:

1. **Taban + korunacak nitelik:** Aynı girdi, test kimlikleri ve beklenen kusurlarla tabanı kilitle. Yalnız değişen testleri seçmek tam koşunun hız hanesine yazılmaz.
2. **Tek değişken:** Her turda tek bir somut değişiklik yap. Tahmini sonuçtan önce yaz (projede `gozlem.toml` varsa oraya).
3. **Ölç ve sına:** Sırayı ters çevir, bilerek bozuk örneği çalıştır; beklenen kusur kaybolursa hız kazancını reddet. Fark temel yolun oynaklığı içindeyse galip ilan etme.
4. **Tut veya geri al:** Skor gerçekten arttıysa ve regresyon yoksa tut, değilse geri al. Aynı teşhis iki kez boşa çıkarsa üçüncü ayarı deneme, altındaki varsayımı sorgula.
5. **Platoda veya sürede dur:** Hedefe ulaşıldığında, art arda iki–üç tur kazanç olmadığında veya süre dolduğunda dur.
6. **Ayrılmış son kontrol (holdout):** Görülmemiş doğrulama verisini geliştirme turlarında açma; **yalnız en sonda bir kez** çalıştır. Olumsuzsa geliştirme sonucunu ve başarısız doğrulamayı birlikte göster (artık görülmemiş sayılmaz).
7. **Görsel ve insan çıktısı:** Makine ölçütü tek başına vekil ölçüttür; insanın okuyacağı/kullanacağı çıktıda hakem bir okuma veya tamamlama görevidir ve sunmadan önce çıktıyı kendi gözünle incele.
