# 📚 Detaylı Kullanım Kılavuzu

## 🎯 Adım Adım: Viral TikTok Slideshow Üretimi

### Adım 1: Viral Bir Slideshow Bul

TikTok'ta şu an viral olan bir slideshow bul. Nasıl anlarsın?

- ✅ Çok fazla görüntülenme (500K+)
- ✅ Yüksek etkileşim (like, comment, share)
- ✅ Benzer videoları çok insanın yaptığını görürsün (#trend hashtag'i)
- ✅ For You Page'de sık sık çıkıyor

### Adım 2: Slideshow'u İndir

**Yöntem 1: SnapTik veya SSSTik kullan**
```
1. TikTok videosunun linkini kopyala
2. SnapTik.app'e git
3. Linki yapıştır ve indir (watermark'sız)
```

**Yöntem 2: TikTok'tan direkt kaydet**
```
1. Video'nun paylaş butonuna tıkla
2. "Save video" seç
```

### Adım 3: Videoyu Frame'lere Ayır

**Yöntem 1: Online Tool (Kolay)**
```
1. ezgif.com/video-to-jpg adresine git
2. Video'yu yükle
3. "Convert to JPG" tıkla
4. Frame'leri tek tek indir
```

**Yöntem 2: FFmpeg (Profesyonel)**
```bash
# Her frame'i çıkar
ffmpeg -i viral_video.mp4 -vf fps=1/1 slide_%03d.jpg

# İlk 7 frame'i al
ffmpeg -i viral_video.mp4 -vf "select='not(mod(n\,30))'" -frames:v 7 slide_%02d.jpg
```

**Yöntem 3: Elle Ekran Görüntüsü (En Basit)**
```
1. Video'yu oynat
2. Her slide'da durdur
3. Ekran görüntüsü al (screenshot)
4. Crop et (gereksiz kısımları kes)
```

### Adım 4: Görselleri Hazırla

Bir klasör oluştur:
```bash
mkdir viral_slides
```

Görselleri klasöre koy ve isimlendirmeleri düzelt:
```
viral_slides/
├── 01_slide.jpg
├── 02_slide.jpg
├── 03_slide.jpg
├── 04_slide.jpg
├── 05_slide.jpg
├── 06_slide.jpg
└── 07_slide.jpg
```

**İpucu**: Kronolojik sırada olması önemli! Hikaye akışını korumak için.

### Adım 5: Aracı Çalıştır

```bash
# Kolay yöntem (interaktif)
python quick_generate.py

# Manuel yöntem
python viral_trend_generator.py ./viral_slides/
```

Program şunları soracak (interaktif modda):
```
Viral slideshow görselleri nerede? > ./viral_slides
Kaç slide üretmek istiyorsun? > 7
Sonuçlar nereye kaydedilsin? > my_viral_prompts.json
```

### Adım 6: Sonuçları İncele

Program tamamlandığında `viral_prompts.json` dosyası oluşacak:

```bash
# JSON'u güzel formatta görmek için
cat viral_prompts.json | python -m json.tool

# veya herhangi bir text editörde aç
code viral_prompts.json  # VS Code
nano viral_prompts.json  # Terminal
```

### Adım 7: Higgsfield'da Görsel Üret

Her slide için:

1. **JSON'dan Promptu Kopyala**
   ```json
   "positive_prompt": "Bu kısmı kopyala..."
   ```

2. **Higgsfield'a Git**
   - https://higgsfield.ai adresine git
   - Giriş yap / Kayıt ol

3. **Promptu Yapıştır**
   - Text box'a `positive_prompt` içeriğini yapıştır
   - Advanced Settings'i aç
   - Negative prompt'u da ekle

4. **Ayarları Yap**
   ```
   Aspect Ratio: 9:16 (Portrait, TikTok format)
   Style: Photorealistic
   Quality: High / Ultra
   Guidance Scale: 7.5
   Steps: 30-50
   ```

5. **Generate Et**
   - "Generate" butonuna tıkla
   - Bekle (30-60 saniye)
   - Sonuç geldiğinde indir

6. **Tekrarla**
   - Her 7 slide için bu işlemi yap
   - İsimlendirmeyi düzenli yap (slide_01.png, slide_02.png, ...)

### Adım 8: TikTok Slideshow Oluştur

**Yöntem 1: TikTok'un Kendi Editörü**
```
1. TikTok uygulamasını aç
2. "+" butonuna tıkla
3. "Upload" seç
4. Ürettiğin 7 görseli seç
5. "Templates" veya "Slideshow" seç
6. Trending müzik ekle
7. Her slide'ın süresini ayarla (0.5-1 saniye)
8. Hashtag'leri ekle (#trend #viral #aesthetic)
9. Post et!
```

**Yöntem 2: CapCut (Daha Profesyonel)**
```
1. CapCut'ı aç
2. New Project
3. 7 görseli sırayla ekle
4. Her birine transition ekle (smooth, fade)
5. Viral müzik ekle ve sync et
6. Text overlay ekle (isteğe bağlı)
7. Export: 9:16, 60fps, high quality
8. TikTok'a yükle
```

## 🎨 İleri Seviye İpuçları

### Daha Doğal Görüntüler İçin

Higgsfield'da şu ekleri dene:

**Realness Boosters:**
```
slight grain, natural imperfections, authentic moment,
unposed, candid, real life, genuine expression
```

**Lighting Magic:**
```
soft natural window light, golden hour, overcast sky,
warm indoor lighting, gentle shadows
```

**Camera Realness:**
```
shot on iPhone 15 Pro, smartphone camera, mobile photography,
slight motion blur, natural depth of field
```

### Karakter Tutarlılığı İçin

Aynı karakteri tüm slide'larda kullanmak istiyorsan:

1. **Seed Kullan**
   - İlk görseli üret
   - Seed numarasını not et
   - Diğer slide'larda aynı seed'i kullan

2. **Detaylı Karakter Tanımı**
   - Saç rengi, göz rengi, boy, kıyafet stil
   - Her prompt'a aynı karakter tanımını ekle

3. **Reference Image (Eğer Higgsfield destekliyorsa)**
   - İlk slide'ı reference olarak kullan
   - Diğerlerinde "consistent character" belirt

### Viral Olma Stratejisi

**Timing:**
- ✅ Sabah 7-9: İşe giderken TikTok'çular
- ✅ Öğle 12-14: Öğle arası
- ✅ Akşam 19-22: Prime time

**Hashtag Stratejisi:**
```
#trend #viral #aesthetic #foryou #fyp
#[niche-specific] (örn: #fashiontiktok #lifestyletiktok)
#[viral-song-name]
```

**İlk Slide Kritik:**
- Hook olmalı
- Dikkat çekmeli
- 0.5 saniye içinde kim olduğunu anlamalılar

**Müzik Seçimi:**
- Şu an trending olan
- Slide sayısına uygun (7 slide = ~7-10 saniye)
- Beat drop'lar önemli anlara denk gelmeli

## 🔧 Sorun Giderme

### "ANTHROPIC_API_KEY bulunamadı" Hatası

```bash
# .env dosyası oluştur
cp .env.example .env

# Düzenle
nano .env

# Ekle
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

### "Hiçbir görsel bulunamadı" Hatası

Dosya uzantılarını kontrol et:
```bash
# Desteklenen formatlar
ls viral_slides/*.jpg
ls viral_slides/*.jpeg
ls viral_slides/*.png
ls viral_slides/*.webp

# Eğer farklı uzantı varsa (örn: .JPG), küçük harfe çevir
rename 's/.JPG/.jpg/' *.JPG
```

### Görseller Çok Yapay Görünüyor

Prompt'ta şu kelimelerden kaçın:
```
❌ perfect, flawless, hyperrealistic, 3D render,
   digital art, CGI, studio lighting, professional studio
```

Bunları ekle:
```
✅ natural, authentic, real photograph, candid,
   imperfect, genuine, unposed, everyday
```

Negative prompt'u mutlaka kullan:
```
cartoon, anime, painting, sketch, artificial,
CGI, 3D render, fake
```

### Higgsfield'da İyi Sonuç Alamıyorum

**Guidance Scale'i ayarla:**
- Çok düşük (3-5): Rastgele, kontrolsüz
- Optimal (7-8): Dengeli
- Çok yüksek (12+): Yapay, aşırı detaylı

**Quality ve Steps:**
- Quality: High veya Ultra
- Steps: 30-50 arası optimal
- 100+ step = çok uzun sürer, fazla fark etmez

## 📊 Örnek Workflow (Baştan Sona)

```
1. [10 dk] Viral slideshow bul ve indir
2. [5 dk]  Frame'lere ayır (ezgif.com)
3. [2 dk]  Klasöre düzenle
4. [3 dk]  Aracı çalıştır (quick_generate.py)
5. [30 dk] Higgsfield'da 7 görsel üret (slide başı ~4 dk)
6. [10 dk] CapCut'ta edit et
7. [5 dk]  TikTok'a yükle

Toplam: ~65 dakika
```

## 🚀 Sonuç

Artık viral TikTok slideshow'ları üretmeye hazırsın!

**Unutma:**
- ✅ Kaliteli input = Kaliteli output
- ✅ Doğallık her şeyden önemli
- ✅ Story flow'a dikkat et
- ✅ Trending müzik kullan
- ✅ İlk slide hook olsun
- ✅ Hashtag'leri akıllıca seç

**İyi şanslar! 🎉**
