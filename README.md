# Rotala – Gezi Rotası Oluşturma Uygulaması

*Rotanı oluştur, keşfe çık.*

Programlamaya Giriş dersi kapsamında Python ve Streamlit kullanılarak geliştirilmiş bir gezi rotası oluşturma uygulamasıdır. Uygulamanın amacı, kullanıcıların seçtikleri şehir, ilgi alanı ve gezi süresine göre kişiselleştirilmiş gezi rotaları oluşturmalarını sağlamaktır.

## Özellikler

- Türkiye'nin 81 ilini kapsayan 418 gezi noktasından oluşan veri arşivi.
- Şehir ve ilgi alanına göre filtreleme.
- Tarih & Arkeoloji, Sanat & Modern Müze, Bilim & Teknoloji ve Açık Hava / Ören Yeri kategorileri.
- Yarım gün (2 durak) ve tam gün (4 durak) seçenekleri.
- MüzeKart'ın geçerli olduğu mekânları filtreleme.
- Aynı rota içerisinde mekânların tekrar etmemesi.
- Mekânlara ait açıklamalar, semt ve giriş bilgileri.
- Dış görünüm fotoğrafları için Google görsel arama bağlantısı.
- Güncel ziyaret günleri ve saatleri için yönlendirme bağlantıları.
- Altın ve karamel tonlarında, sade ve kullanıcı dostu arayüz.

## Nasıl Çalıştırılır?

1. Bilgisayarınızda Python ve Visual Studio Code kurulu olmalıdır.
2. GitHub üzerinden Code > Download ZIP seçeneği ile projeyi indirin.
3. ZIP dosyasını ayıklayın ve proje klasörünü VS Code ile açın.
4. Microsoft Python eklentisinin kurulu olduğundan emin olun.
5. Terminal > New Terminal seçeneği ile terminali açın.
6. app.py dosyasını açın ve sağ üst köşedeki Run Python File (▶) butonuna basın.
7. İlk çalıştırmada gerekli kütüphaneler otomatik olarak kurulur. Kurulumun tamamlanmasını bekleyin.
8. Uygulama tarayıcı üzerinden açılır.

Not: İlk kurulum için internet bağlantısı gereklidir.

## Kod Yapısı

Proje üç temel Python dosyasından oluşmaktadır. Arayüz, veri arşivi ve rota oluşturma işlemleri ayrı dosyalarda tutulmuştur.

| Dosya | Görevi |
|---|---|
| `app.py` | Kullanıcı arayüzü, tercihlerin alınması ve sonuçların gösterilmesi. |
| `muzeler.py` | Şehir ve gezi noktalarının bilgilerinin saklanması. |
| `rota.py` | Filtreleme ve rota oluşturma işlemleri. |
| `requirements.txt` | Gerekli kütüphane bilgisi. |
| `.streamlit/config.toml` | Renk ve tema ayarları. |
| `baslik.jpg` | Uygulama logosu ve üst başlık görseli. |
| `sehir_baslik.jpg` | Şehir seçimi başlık görseli. |
| `tercihler.jpg` | Tercihler bölümünün başlık görseli. |
| `README.md` | Projenin tanıtımı ve kullanım açıklamaları. |

## Rota Nasıl Oluşturuluyor?

1. **Tercihleri Al:** Kullanıcının şehir, ilgi alanı, gezi süresi ve MüzeKart tercihleri alınır.
2. **Filtrele:** `filtrele()` fonksiyonu ile tercihlere uygun mekânlar belirlenir.
3. **Rota Oluştur:** `rota_olustur()` fonksiyonu ile gezi süresine uygun sayıda mekân `random.sample()` kullanılarak rastgele seçilir.
4. **Sırala ve Göster:** Seçilen mekânlar semt bilgisine göre sıralanarak kullanıcıya gösterilir.

Yeterli sayıda mekân bulunmadığında kullanıcıya bilgilendirme mesajı gösterilir.

Uygulama en kısa ulaşım yolunu hesaplamak yerine kullanıcının tercihlerine uygun gezi önerileri oluşturur. Giriş koşulları ve ziyaret saatleri değişebileceğinden güncel kaynaklardan kontrol edilmelidir.

## Kullanılan Python Konuları

Değişkenler, listeler, sözlükler, demetler (tuple), fonksiyonlar, koşul ifadeleri, `for` döngüsü, f-string, `try-except` ile hata yakalama, modül kullanımı, filtreleme ve sıralama işlemleri.

## Kullanılan Teknolojiler ve Kütüphaneler

- **Python:** Uygulamanın kodlanması.
- **Streamlit:** Kullanıcı arayüzünün oluşturulması.
- **random:** Rastgele mekân seçimi.
- **pathlib:** Dosya ve klasör yollarının yönetilmesi.
- **urllib.parse:** Arama bağlantılarının oluşturulması.
- **subprocess ve sys:** Çalışma ortamının hazırlanması ve uygulamanın başlatılması.
- **Visual Studio Code:** Kodların düzenlenmesi ve çalıştırılması.

Uygulama kodları Python ile hazırlanmıştır.

## Yapay Zekâ Kullanımı

**Kullandığım araç:** ChatGPT

Projenin planlanması, kodların hazırlanması, veri arşivinin oluşturulması, rota algoritmasının geliştirilmesi, arayüz tasarımı ve hata kontrolleri aşamalarında ChatGPT'den destek aldım. Projenin özelliklerini, renklerini ve tasarım tercihlerini kendim belirledim. Geliştirme sürecinde ihtiyaç duyduğum düzenlemeleri yapay zekâ desteğiyle gerçekleştirdim.
