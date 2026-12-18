# Dış Açık Kaynak Ürün ve Tek Mekanizma Sökümü

Konuyla ilgili bir açık kaynak araç, kütüphane veya ürün varsa (ör. OpenUI, Neo4j, Perseus, Flyway) "dışa bağımlılık yok" diyerek toptan reddetme. Üç düzeyde değerlendir:

1. **Doğrudan kur:** Projenin kuralları bağımlılığa izin veriyorsa ve ürünün tamamı düşük bakım bedeliyle işi çözüyorsa.
2. **Tek mekanizmayı kodundan söküp uyarla:** Ürünün tamamı ağır ama içindeki tek bir parça parlaksa (aşağıdaki yöntem).
3. **Yalnız mimari desenini al:** Kodu değil, veri/durum/sözleşme modelini kendi yapımıza taşı.

Hangi düzeyin seçileceğini projenin kendi kuralı belirler (ör. Nereus'ta dış bağımlılık yerine kodu okuyup Nereus'ta yazma kuralı geçerlidir; başka projede doğrudan kurmak meşru olabilir).

## Tek mekanizma söküm yöntemi

1. **Yerel kusura küçük bir girdi seç:** Kendi projemizdeki somut bir örnekle başla (ör. çevrimli bir graf yolu veya gerçek bir kural maddesi).
2. **Pazarlama sayfasını geç, teste ve koda in:** Erişime izinli kaynak kodda o girdiyi karşılayan birim testten başlayıp tek bir işlevin girişini, çıkışını ve koruduğu değişmezleri izle.
3. **Kanıtı sabitle:** Depo adresi, sabit sürüm/commit, dosya yolu:satır, varsa test komutu ve gerçek çıktı. Belge okuma, kod okuma ve canlı çalıştırmayı ayrı işaretle.
4. **Yerel kısıtlarla yürüt:** Aynı mekanizmayı bizim küçük yerel girdimiz üzerinde yürüt; hangi durumda kırıldığını, en küçük yerel karşılığını, alınmayacak altyapıyı ve vazgeçme maliyetini yaz.
5. **Engel iş kalemidir:** "Yalnız Linux", "sürüm uyumsuz" gibi engelleri ret gerekçesi değil bedelli iş kalemi olarak yaz.

Not: İstişare izni kod kopyalama, paket kurulumu veya dışarı veri gönderme yetkisi vermez; söküm bulgusu istişare dosyasına yazılır.
