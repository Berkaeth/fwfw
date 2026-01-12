# 🚀 Viral TikTok Trend Generator

**Viral olan TikTok slideshow'larından ilham alarak, doğal görünümlü yeni içerik promptları üreten yapay zeka destekli araç.**

TikTok'ta viral olan bir slideshow gördünüz mü? İşte bu araç, o viral içeriği analiz edip sizin için benzersiz, ama viral potansiyeli yüksek varyasyonlar oluşturur. Ve en önemlisi: **Üretilen görseller yapay zeka ile yapıldığı belli olmaz!** Tamamen doğal, gerçek fotoğraf gibi görünür.

## ✨ Özellikler

- 🎯 **Viral Analiz**: Claude Vision ile viral slideshow'ları derinlemesine analiz eder
- 🎨 **Doğal Promptlar**: Yapay zeka belli olmayan, gerçekçi fotoğraf promptları
- 🔄 **Akıllı Varyasyon**: Aynısını değil, ilham alınmış farklı versiyonlar
- 📱 **TikTok Optimized**: 9:16 aspect ratio, story flow, hook strategy
- 🎬 **Higgsfield Ready**: Direkt Higgsfield'a kopyala-yapıştır
- 💡 **İpuçları**: Her slide için profesyonel content creator tavsiyeleri

## 🎬 Nasıl Çalışır?

```
Viral Slideshow → Claude Vision Analizi → Trend Extraction → Varyasyon Üretimi → Doğal Promptlar
```

1. **Input**: Viral TikTok slideshow'dan 6-7 fotoğraf
2. **Analiz**: AI tema, mood, stil, renkler, viral faktörleri analiz eder
3. **Varyasyon**: Benzer vibe'da ama farklı execution ile yeni slideshow planı
4. **Output**: Her slide için Higgsfield-ready, doğal görünümlü promptlar

## 🚀 Hızlı Başlangıç

### 1. Kurulum

```bash
# Repository'yi klonla
git clone <repo-url>
cd fwfw

# Bağımlılıkları yükle
pip install -r requirements.txt

# API key'ini ayarla
cp .env.example .env
# .env dosyasını düzenle ve ANTHROPIC_API_KEY'i ekle
```

### 2. Kullanım

#### Kolay Yöntem (İnteraktif)

```bash
python quick_generate.py
```

Program size soracak:
- Viral slideshow görselleri nerede?
- Kaç slide üretmek istiyorsun?
- Sonuçlar nereye kaydedilsin?

#### Manuel Yöntem

```bash
# Klasördeki tüm görselleri kullan
python viral_trend_generator.py ./viral_slides/

# Belirli dosyaları kullan
python viral_trend_generator.py slide1.jpg slide2.jpg slide3.jpg
```

### 3. Sonuçları Kullan

Program `viral_prompts.json` dosyası oluşturacak:

```json
{
  "analysis": {
    "theme": "lifestyle vlog",
    "mood": "casual and relatable",
    "viral_factors": [...],
    ...
  },
  "variations": [
    {
      "slide_number": 1,
      "description": "Opening shot...",
      "higgsfield_prompt": {
        "positive_prompt": "Young woman in cozy apartment, morning light streaming through window, candid smartphone shot, natural daylight photography, authentic colors, genuine moment, portrait orientation...",
        "negative_prompt": "cartoon, anime, painting, CGI, 3D render...",
        "settings_recommendation": {
          "aspect_ratio": "9:16",
          "quality": "high",
          "style": "photorealistic"
        }
      },
      "tips": "İlk 0.5 saniyede dikkat çekmeli..."
    },
    ...
  ]
}
```

## 🎨 Higgsfield'da Kullanım

1. `viral_prompts.json` dosyasını aç
2. İlk slide'ı bul
3. `positive_prompt` kısmını **tamamen** kopyala
4. Higgsfield'a git:
   - Prompt kutusuna yapıştır
   - Negative prompt'u da ekle
   - Ayarlar:
     - **Aspect Ratio**: 9:16 (TikTok format)
     - **Style**: Photorealistic
     - **Quality**: High
     - **Guidance Scale**: 7.5
5. Generate'e bas!
6. Diğer slide'lar için tekrarla

## 📊 Örnek Çıktı

```
🎯 Viral Trend Analizi
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tema          lifestyle vlog
Mood          casual and energetic
Vibe          relatable and authentic
Çekim Stili   candid smartphone
Işıklandırma  natural window light

📋 Görsel Elementler:
  • Cozy home environment
  • Morning coffee ritual
  • Casual outfit (oversized sweater)
  • Warm color tones
  • Plants in background

🔥 Viral Faktörler:
  • Highly relatable daily routine
  • Aesthetic but achievable
  • Natural and unposed
  • Cozy vibe appeals to target audience

───────────────────────────────────────
📝 Slide 1/7 - ATTENTION_GRABBER
───────────────────────────────────────
Prompt:
Young woman waking up in minimalist bedroom,
golden morning sunlight, messy hair, authentic
moment, shot on iPhone 15 Pro, natural window
light, candid smartphone shot, slightly grainy,
real photograph, not AI generated, close-up shot,
intimate framing, natural imperfections, candid
moment, 9:16 aspect ratio

💡 İpucu: İlk 0.5 saniyede dikkat çekmeli.
Parlak renkler veya ilginç açı kullan.
```

## 🎯 Neden Bu Araç?

### ❌ Eski Yöntem
- Manuel prompt yazma
- Viral trend'i anlamak için saatler
- Her slide için ayrı düşünmek
- AI belli olan fake görüntüler
- Tutarsız stil

### ✅ Bu Araçla
- ⚡ 2 dakikada 7 slide promptu
- 🤖 AI viral trendi otomatik analiz eder
- 🎨 Tutarlı story flow
- 📸 Gerçek fotoğraf gibi görünür
- 💡 Her slide için profesyonel ipuçları

## 🔧 Konfigürasyon

`config.py` dosyasında özelleştirmeler yapabilirsiniz:

```python
# Kaç slide istiyorsun?
DEFAULT_SLIDESHOW_COUNT = 7

# Fotoğraf stilleri
PHOTOGRAPHY_STYLES = [
    "professional iPhone photography",
    "candid smartphone shot",
    "natural daylight photography",
    ...
]

# Varyasyon stratejileri
VARIATION_STRATEGIES = [
    "different_location",
    "different_style",
    "different_mood",
    ...
]
```

## 🎓 Pro İpuçları

### Daha İyi Sonuçlar İçin:

1. **Kaliteli Input**: Net, yüksek çözünürlüklü viral slideshow görselleri kullan
2. **Tutarlı Tema**: Benzer temalı slideshow'ları bir arada analiz et
3. **Trend Timing**: Çok yeni veya çok eski değil, şu an viral olan içerikleri kullan
4. **Iteration**: İlk sonuç tam istediğin gibi değilse, yeniden üret (her seferinde farklı olur)

### Higgsfield'da:

1. **Seed Kontrolü**: Aynı seed'i kullanarak tutarlı karakter oluşturabilirsin
2. **Batch Generation**: 4-6 varyasyon üret, en iyisini seç
3. **Negative Prompt**: Mutlaka ekle - AI look'u önler
4. **Guidance Scale**: 7-8 arası optimal (çok yüksek = yapay görünüm)

## 📁 Proje Yapısı

```
fwfw/
├── viral_trend_generator.py    # Ana uygulama
├── prompt_templates.py          # Prompt generation engine
├── config.py                    # Ayarlar ve sabitler
├── quick_generate.py           # Hızlı kullanım scripti
├── requirements.txt            # Python bağımlılıkları
├── .env.example               # API key örneği
└── README.md                  # Bu dosya
```

## 🤝 Katkıda Bulunma

Bu proje aktif geliştiriliyor. Önerileriniz için issue açabilirsiniz!

## 📝 Lisans

MIT License

## 🙏 Teşekkürler

- **Claude (Anthropic)**: Görsel analiz için
- **Higgsfield AI**: Görsel üretim için
- **TikTok Creators**: Viral içerikler için ilham

---

**Made with ❤️ for viral content creators**

🚀 Hemen dene ve viral ol!
