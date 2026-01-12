# 🎬 Çok Basit Kullanım Rehberi

## Ne Yapıyor Bu Sistem?

1. Sen viral bir TikTok slideshow'unun fotoğraflarını veriyorsun (6-7 tane)
2. Sistem o viral içeriği analiz ediyor
3. Benzer ama farklı, viral olabilecek yeni fotoğraflar oluşturuyor
4. Oluşan fotoğraflar gerçek çekim gibi görünüyor (yapay zeka belli olmuyor)

## 🚀 Hızlı Başlangıç (3 Adım)

### ADIM 1: Kurulum Yap

Terminalde şunları yaz:

```bash
# Klasöre git
cd /home/user/fwfw

# Gerekli programları yükle
pip install anthropic requests pillow python-dotenv streamlit
```

### ADIM 2: API Anahtarlarını Ekle

1. `.env` dosyası oluştur:
```bash
nano .env
```

2. İçine şunları yaz (kendi API anahtarlarınla):
```
ANTHROPIC_API_KEY=sk-ant-buraya-kendi-anahtarini-yaz
HIGGSFIELD_API_KEY=buraya-higgsfield-anahtarini-yaz
```

3. Kaydet ve çık (CTRL+O, Enter, CTRL+X)

### ADIM 3: Çalıştır!

İki seçenek var:

#### SEÇENEK A: Web Arayüzü (Kolay)

```bash
streamlit run app.py
```

Tarayıcında açılacak. Oradan:
1. Fotoğrafları sürükle-bırak
2. Butona tıkla
3. Sonuçları indir

#### SEÇENEK B: Terminal (Manuel)

```bash
python main.py foto1.jpg foto2.jpg foto3.jpg
```

## 📝 Test Etmek İçin (API Anahtarı Olmadan)

API anahtarın yoksa önce test et:

```bash
# Test fotoğrafları oluştur
mkdir test_images

# Mock mode ile test et (gerçek API çağrısı yapmaz)
python example_usage.py
```

## 🎯 Gerçek Kullanım Örneği

Diyelim ki elimizde viral bir "beach sunset" slideshow'u var:

```bash
# 1. Klasör oluştur, fotoğrafları koy
mkdir viral_trend
# (Viral slideshow fotoğraflarını viral_trend/ klasörüne koy)

# 2. Sistemi çalıştır
python main.py viral_trend/*.jpg -n 3

# 3. Sonuçlar generated_images/ klasöründe!
ls generated_images/
```

## ❓ Sorun mu Var?

### "API anahtarım yok"
- Anthropic API: https://console.anthropic.com/ adresinden al
- HiggsField API: HiggsField sitesinden kayıt ol

### "Komutlar çalışmıyor"
```bash
# Python versiyonunu kontrol et
python --version  # veya python3 --version

# Eğer python3 dersen çalışıyorsa:
python3 main.py ...
streamlit run app.py
```

### "Fotoğraf yolunu bulamıyor"
```bash
# Tam yol kullan:
python main.py /tam/yol/foto1.jpg /tam/yol/foto2.jpg

# VEYA klasöre git:
cd /klasor/yolu
python /home/user/fwfw/main.py *.jpg
```

## 💡 İpuçları

1. **İlk defa kullanıyorsan** → Web arayüzünü kullan (streamlit run app.py)
2. **Hızlı test için** → Mock mode kullan (--mock parametresi)
3. **Çok fotoğraf üreteceksen** → Terminal kullan, script yaz

## 🎬 En Basit Kullanım

```bash
# 1. Kurulumu yap
cd /home/user/fwfw
pip install -r requirements.txt

# 2. Web arayüzünü aç
streamlit run app.py

# 3. Tarayıcıda aç, fotoğrafları yükle, başlat!
```

**HEPSİ BU KADAR!** 🚀
