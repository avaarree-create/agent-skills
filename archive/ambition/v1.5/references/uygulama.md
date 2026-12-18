# Uygulama (anlaşma onaylandıktan sonra)

Bu dosyayı yalnız Fatih anlaşmayı onaylayınca oku. Anlaşma kapsamı bağlar. Derinliği bağlamaz: çıta yukarı açıktır.

## 1. Erişimi kur

Önce aletin kurulu olduğuna ve erişimin olduğuna bak: veri, komut, ortam. Kurulamıyorsa:
- nedeni yaz;
- Fatih'e tek satır istek gönder: alet, ne kazandırır, bedeli;
- eldeki araçla geçici sürümü kur;
- farkı "çerçeve dışı" satırına yaz.

Bitti ölçütü: Adım 2'deki her aletin ya çalıştığı ya da geçici sürümü belli.

## 2. Tahmini kaydet

Ölçülecek her yeni iddianın tahminini ve karar kuralını sonuçtan önce yaz. Projede gözlem defteri varsa oraya yaz. Mümkünse görülmemiş veride tahmin et ve sına.

Bitti ölçütü: tahmin, sonuçtan önceki bir commit'te.

## 3. Aleti çalıştır

Tasarımdaki adımları sırayla yap. Her adımın sonunda:
- bitti ölçütüne bak;
- sonuç planı doğruluyor mu, değiştiriyor mu? Değiştiriyorsa planı güncelle. İkinci adımın sonucu dördüncü adımı geçersiz kılmış olabilir.
- Aynı düzeltme iki kez tutmadıysa teşhis yanlıştır. Dur ve iki denemenin altındaki varsayımı sına.

Aleti anmak kullanmak değildir. Alet çalışır, çıktısı gösterilir.

## 4. Kabulü çürüt

İşin en çok dayandığı kabulü ham kaynaktan yeniden üretmeye çalış. Sonuç üçünden biridir: tuttu, tutmadı, denenemedi (neden). Tutmayan ve denenemeyen kabul projenin açık uç defterine girer.

## 5. Alt ajan brifi

Alt ajana iş verirken brife şunlar girer:
- aletin çıktısı (dosya yolu ya da komut);
- sayılı hedef;
- hakemin komutu;
- her kaynak için "ne alınır, ne alınmaz, neden" tablosu.

Dönüşte kabul denetimi yap. Tablo boşsa ya da ajan kaynağı okuyup geçmişse işi geri gönder. Dış gözü şablonu göstermeden çalıştır ve tek soru sor: "Alanın en iyisi burada neyi yapardı, burada yok?"

## 6. Teslim

Teslim raporunun başında **söz ve teslim** tablosu durur:

| Anlaşmada | Gerçekleşen | Kanıt |
|---|---|---|

- Kaçan satır gerçek sayısıyla yazılır. Hedefi tutturmak için iş küçültülmez.
- Son satır: **çıtaya göre neredeyiz.** Çıtayı nerede aştık, nerede geride kaldık?

Bitti ölçütü: tablonun her satırında kanıt (dosya:satır, komut çıktısı ya da test adı) var.
