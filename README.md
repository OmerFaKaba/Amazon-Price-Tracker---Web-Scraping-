# AmazonPriceTracker--- Web-Scraping-

Bu proje, **Amazon.co.uk** üzerinden belirli ürünlerin fiyatlarını takip etmek için geliştirilmiş bir **web scraping** uygulamasıdır.  
Amaç, ürünlerin fiyatlarını düzenli aralıklarla kontrol ederek veritabanına kaydetmek ve indirim olduğunda kullanıcıyı bilgilendirmektir.



---

## 🚀 Özellikler
- Amazon ürün sayfalarından **başlık ve fiyat bilgisi** çekme  
- İstenen **kontrol fiyatı** ile karşılaştırma yaparak indirimleri tespit etme  
- Sonuçları **MySQL veritabanına kaydetme**  
- **30 saniyede bir otomatik kontrol** döngüsü  

---

## 🛠 Kullanılan Teknolojiler
- **Python**  
- **Requests** & **BeautifulSoup** → Web scraping  
- **MySQL** → Veri kaydı   

---

## 🌐 Sık Karşılaşılan HTTP Durum Kodları
Web sitelerine istek gönderildiğinde, sunucu bize isteğin başarı durumunu gösteren bir **HTTP durum kodu** döndürür.  
Yaklaşık 70-80 adet durum kodu vardır fakat en sık karşılaşılanlar şunlardır:

- **HTTP 200** : İstek başarılı, sayfa sorunsuz şekilde döndü.  
- **HTTP 403** : Siteye erişim izni engellendi.  
- **HTTP 404** : Sayfa bulunamadı.  
- **HTTP 500** : Sunucu hatası, istek tamamlanamadı.  

---

## 📦 Requests Modülü
`requests` modülü, Python’da en çok kullanılan HTTP istemci kütüphanesidir.  
Başlıca özellikleri:  
1. Web sitelerine **GET, POST** gibi istekler gönderebilir.  
2. Web sayfalarının **content** bilgisine erişilebilir.  
3. Kullanımı kolay ve hızlıdır.  

Örnek:  
```python
import requests

url = "https://www.amazon.co.uk/"
r = requests.get(url)
print(r.status_code)  # 200 -> Başarılı erişim
```

### ⚙️ Kurulum

1. Bu repository’i klonlayın:

```
git clone https://github.com/kullanici_adi/amazon-price-tracker.git
cd amazon-price-tracker
```

2. Gerekli kütüphaneleri yükleyin:
```
pip install -r requirements.txt
```

3. product_url.txt dosyasında takip etmek istediğiniz ürün linklerini ve hedef fiyatı ekleyin:
```
https://www.amazon.co.uk/example-product price:800
```

4. MySQL üzerinde product isminde bir veritabanı ve products tablosu oluşturun:
```sql
CREATE DATABASE product;
USE product;
CREATE TABLE products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    price FLOAT,
    date DATETIME,
    site VARCHAR(50)
);
```

5. Scripti çalıştırın:
```
Scripti çalıştırın:
```


## 📊 Örnek Çıktı
```yaml
Title : ASUS VivoBook 14
Price : 750.0
Check_price : 800.0
There is a discount.

```












