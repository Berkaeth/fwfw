# 🎬 Viral TikTok Trend Generator

**Viral TikTok trendlerini analiz edip, doğal görünümlü yeni viral içerikler oluştur!**

Bu sistem, viral olan TikTok slideshow'larını (6-7 fotoğraflık) analiz eder ve benzer viral potansiyele sahip ama **farklılaştırılmış**, **doğal görünümlü** yeni içerikler üretir.

## ✨ Özellikler

- 🔍 **Akıllı Trend Analizi**: Claude AI ile viral slideshow'ların derinlemesine analizi
- 🎨 **Doğal Prompt Generation**: Yapay zeka belli olmayan, gerçek fotoğraf gibi promptlar
- 🖼️ **HiggsField Entegrasyonu**: Yüksek kaliteli görsel oluşturma
- 🔄 **Çoklu Varyasyon**: Her trend için farklı konseptlerde içerikler
- 🌅 **Otantik Görünüm**: Golden hour, telefon kamerası estetiği, doğal ışıklandırma
- 🚀 **Kolay Kullanım**: Hem CLI hem web arayüzü

## 🎯 Nasıl Çalışır?

1. **Viral Slideshow Gir** → Viral olan bir TikTok slideshow'unun görsellerini yükle
2. **Trend Analizi** → Sistem, görselleri analiz eder (stil, ışıklandırma, tema, atmosfer)
3. **Farklılaştırma** → Aynı viral faktörleri koruyarak farklı konseptler üretir
4. **Doğal Görünüm** → Yapay zeka belli olmayan, gerçek çekim gibi promptlar oluşturur
5. **Görsel Üret** → HiggsField ile yüksek kaliteli görseller oluşturur

## 🚀 Kurulum

### 1. Repository'yi klonla

```bash
git clone https://github.com/Berkaeth/fwfw.git
cd fwfw
```

### 2. Python bağımlılıklarını yükle

```bash
pip install -r requirements.txt
```

### 3. API anahtarlarını ayarla

`.env` dosyası oluştur:

```bash
cp .env.example .env
```

`.env` dosyasını düzenle ve API anahtarlarını ekle:

```env
ANTHROPIC_API_KEY=sk-ant-...
HIGGSFIELD_API_KEY=hf_...
```

## 💻 Kullanım

### Web Arayüzü (Önerilen)

```bash
streamlit run app.py
```

Tarayıcında açılacak olan arayüzde:
1. Viral slideshow görsellerini yükle
2. "Trend Analizi Yap" butonuna tıkla
3. Sonuçları incele ve "Yeni İçerikler Oluştur" butonuna tıkla
4. Görsellerini indir!

### Command Line Interface

```bash
python main.py viral_slide_1.jpg viral_slide_2.jpg viral_slide_3.jpg -n 3
```

**Parametreler:**
- `-n, --num-variations`: Kaç farklı varyasyon oluşturulsun (varsayılan: 3)
- `-o, --output`: Çıktı klasörü (varsayılan: generated_images/)
- `--mock`: Test modu (API çağrıları yapmadan)
- `--analyze-only`: Sadece analiz yap, görsel üretme

### Örnek Kullanım

```bash
# Viral trend'i analiz et ve 5 farklı varyasyon oluştur
python main.py images/viral/*.jpg -n 5 -o output/my_trend/

# Sadece analiz yap
python main.py images/viral/*.jpg --analyze-only

# Mock mode ile test et (API çağrıları yapmadan)
python main.py images/test/*.jpg --mock
```

## 📁 Proje Yapısı

```
fwfw/
├── config.py              # Konfigürasyon ve ayarlar
├── analyzer.py            # Viral trend analiz modülü
├── prompt_generator.py    # Doğal prompt oluşturma modülü
├── image_generator.py     # HiggsField görsel üretim modülü
├── main.py               # CLI uygulaması
├── app.py                # Streamlit web arayüzü
├── requirements.txt      # Python bağımlılıkları
├── .env.example         # Örnek environment dosyası
└── README.md            # Dokümantasyon
```

## 🎨 Doğallık Stratejisi

Sistem, yapay zeka belli olmayan görüntüler için şu teknikleri kullanır:

### ✅ Eklediklerimiz:
- 📱 "shot on iPhone", "smartphone photography"
- 🌅 "golden hour", "natural lighting", "candid moment"
- 🎞️ "film grain", "slight motion blur", "authentic"
- 📸 "amateur photography", "everyday moment"

### ❌ Engellenenler (Negative Prompts):
- 🚫 "3d render", "digital art", "CGI"
- 🚫 "perfect lighting", "studio lighting"
- 🚫 "illustration", "painting", "cartoon"
- 🚫 "photoshop", "overly saturated"

## 🔧 Gelişmiş Ayarlar

`config.py` dosyasından özelleştirebilirsin:

```python
# Görsel boyutları (TikTok vertical format)
IMAGE_WIDTH = 1080
IMAGE_HEIGHT = 1920

# Her slideshow için görsel sayısı
NUM_IMAGES_PER_SLIDESHOW = 7

# Varyasyon sayısı
NUM_VARIATIONS = 3
```

## 🌟 Örnekler

### Input (Viral Trend):
```
Viral slideshow: Beach sunset aesthetic
- 7 fotoğraf
- Golden hour ışıklandırması
- Aesthetic vibes
- Arkadaşlarla plaj
```

### Output (Üretilen Varyasyonlar):

**Varyasyon 1**: Mountain sunset with friends
- Plaj yerine dağ manzarası
- Aynı golden hour estetiği
- Benzer arkadaşlık teması

**Varyasyon 2**: City rooftop golden hour
- Şehir çatısı lokasyonu
- Kentsel estetik
- Aynı sıcak ışıklandırma

**Varyasyon 3**: Lake camping aesthetic
- Göl kenarı kamp
- Doğa teması
- Benzer sıcak atmosfer

## 🤝 Katkıda Bulunma

Pull request'ler memnuniyetle karşılanır! Büyük değişiklikler için önce issue açın.

## 📜 Lisans

MIT License - Detaylar için LICENSE dosyasına bakın.

## 🆘 Sorun Giderme

### API Anahtarı Hatası
```
ValueError: ANTHROPIC_API_KEY is required in .env file
```
**Çözüm**: `.env` dosyasına API anahtarlarını ekle

### HiggsField API Hatası
```
❌ HiggsField API hatası: ...
```
**Çözüm**:
1. HiggsField API anahtarının doğru olduğundan emin ol
2. API limitlerini kontrol et
3. `--mock` parametresiyle test et

## 📞 İletişim

Sorular için issue aç veya pull request gönder!

---

**Made with ❤️ for viral content creators**

🎬 Haydi viral içerikler üret! 🚀
