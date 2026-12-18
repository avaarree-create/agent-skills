# Uygulama ve Alt Ajan Brifi (yalnız kullanıcı "uygula / yürü" deyince)

`ambition` varsayılan olarak istişare merceğidir. Bu dosyayı yalnızca kullanıcı istişare sonrasında uygulamaya geçme komutu verdiğinde oku.

## 1. Erişim ve önceden tahmin
- Önce araçların kurulu olduğunu ve erişimi doğrula; kurulamıyorsa nedeni ve bedeliyle tek satır istek gönder, geçici sürümü eldeki araçla kur, farkı açıkça yaz.
- Ölçülecek her yeni iddianın tahminini ve karar kuralını sonuçtan önce kaydet (projede `gozlem.toml` varsa oraya).

## 2. Yürütme ve Hill Climbing
- Adımları sırayla uygula; her adım sonunda bitti ölçütünü ve sonucun kalan planı değiştirip değiştirmediğini kontrol et.
- Ölçülebilir optimizasyon/iyileştirmede [deney.md](deney.md) içindeki Hill Climbing döngüsünü izle (tek değişken, oynaklık kontrolü, ayrılmış son doğrulama verisini yalnız en sonda bir kez aç).
- Aynı düzeltme iki kez tutmadıysa dur ve altındaki varsayımı sına.

## 3. Alt ajan brifi ve kabul denetimi
Alt ajan `/ambition` çağıramaz; brife o göreve özel şunlar girer:
- aletin çıktısı (dosya yolu ya da komut), sayılı hedef ve bağımsız hakem komutu;
- her dış kaynak için "ne alınır, ne alınmaz, neden" tablosu (varsa);
- kanıt ve hasım şartı: iddiayı gerçek veri/komutla sına, `dosya:satır` ver ve "bu nerede patlar / terk edilir?" sorusunu yanıtla.

Dönüşte kabul denetimi yap: uygulayıcının ya da alt ajanın önerisi kullanıcıya iletilmeden önce aynı hasım ve çıta denetiminden geçer; maliyet gerekçesiyle standardı düşüren veya muafiyet öneren seçenek iletilmez.

## 4. Teslim
Teslim raporunun başında **söz ve teslim** tablosu durur (`Anlaşmada | Gerçekleşen | Kanıt`). Kaçan satır gerçek sayısıyla yazılır; hedefi tutturmak için iş küçültülmez.
