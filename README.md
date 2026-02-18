# Sanal Kalem & Çizim Tahtası (Virtual Pen) 🖊️

Bu proje, Python ve OpenCV kütüphaneleri kullanılarak geliştirilmiş bir **Görüntü İşleme** uygulamasıdır. Kamera karşısında belirlenen renkli bir nesneyi (örneğin bir kalem kapağı) takip ederek bilgisayar ekranına gerçek zamanlı çizim yapmanızı sağlar.

## ✨ Özellikler
* **Renk Algılama:** HSV renk uzayı kullanılarak nesne takibi yapılır.
* **Gerçek Zamanlı Çizim:** Nesne hareket ettikçe ekran üzerinde çizgi oluşturulur.
* **Farklı Renk Seçenekleri:** Mavi, Yeşil, Kırmızı ve Sarı gibi renklerle çizim yapabilme.
* **Ekranı Temizle:** Tek bir hareket veya buton ile çizim tahtasını sıfırlama.

## 🛠️ Gereksinimler
Projenin çalışması için aşağıdaki kütüphanelerin yüklü olması gerekir:

```bash
pip install opencv-python numpy
