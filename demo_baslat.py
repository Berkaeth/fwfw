#!/usr/bin/env python3
"""
DEMO - Viral TikTok Trend Generator
En basit kullanım örneği
"""

print("""
╔══════════════════════════════════════════════════════════════╗
║     🎬 VIRAL TIKTOK TREND GENERATOR - DEMO                  ║
╚══════════════════════════════════════════════════════════════╝

Bu sistem şunu yapıyor:
1. Viral TikTok slideshow fotoğraflarını analiz et
2. Benzer ama farklı konseptler oluştur
3. Gerçek fotoğraf gibi görünen yeni içerikler üret

Şimdi size adım adım göstereceğim!
""")

import os
import sys

print("\n" + "="*60)
print("📋 ADIM 1: Kurulum Kontrolü")
print("="*60)

# Check Python version
print(f"\n✓ Python versiyonu: {sys.version.split()[0]}")

# Check dependencies
try:
    import anthropic
    print("✓ Anthropic kütüphanesi yüklü")
except ImportError:
    print("✗ Anthropic kütüphanesi YOK - Yükleniyor...")
    os.system("pip install anthropic")

try:
    import streamlit
    print("✓ Streamlit yüklü")
except ImportError:
    print("✗ Streamlit YOK - Yükleniyor...")
    os.system("pip install streamlit")

try:
    from PIL import Image
    print("✓ Pillow (görsel işleme) yüklü")
except ImportError:
    print("✗ Pillow YOK - Yükleniyor...")
    os.system("pip install pillow")

try:
    from dotenv import load_dotenv
    print("✓ python-dotenv yüklü")
except ImportError:
    print("✗ python-dotenv YOK - Yükleniyor...")
    os.system("pip install python-dotenv")

print("\n" + "="*60)
print("🔑 ADIM 2: API Anahtarları Kontrolü")
print("="*60)

# Check for .env file
if os.path.exists('.env'):
    print("\n✓ .env dosyası var")
    from dotenv import load_dotenv
    load_dotenv()

    anthropic_key = os.getenv('ANTHROPIC_API_KEY')
    higgsfield_key = os.getenv('HIGGSFIELD_API_KEY')

    if anthropic_key and anthropic_key != 'your_anthropic_api_key_here':
        print("✓ ANTHROPIC_API_KEY ayarlanmış")
        has_anthropic = True
    else:
        print("✗ ANTHROPIC_API_KEY eksik")
        has_anthropic = False

    if higgsfield_key and higgsfield_key != 'your_higgsfield_api_key_here':
        print("✓ HIGGSFIELD_API_KEY ayarlanmış")
        has_higgsfield = True
    else:
        print("✗ HIGGSFIELD_API_KEY eksik")
        has_higgsfield = False
else:
    print("\n✗ .env dosyası YOK")
    print("\n📝 .env dosyası oluşturuluyor...")

    with open('.env', 'w') as f:
        f.write("""# API Anahtarlarını buraya gir
ANTHROPIC_API_KEY=buraya-anthropic-anahtarini-yaz
HIGGSFIELD_API_KEY=buraya-higgsfield-anahtarini-yaz
""")
    print("✓ .env dosyası oluşturuldu!")
    print("\n⚠️  ŞİMDI YAP:")
    print("   1. .env dosyasını aç")
    print("   2. API anahtarlarını gir")
    print("   3. Bu scripti tekrar çalıştır")
    has_anthropic = False
    has_higgsfield = False

print("\n" + "="*60)
print("🎯 ADIM 3: Nasıl Kullanılır?")
print("="*60)

print("\n📱 SEÇENEK 1: Web Arayüzü (EN KOLAY)")
print("-" * 60)
print("""
Terminalde şunu yaz:
    streamlit run app.py

Sonra tarayıcıda açılacak. Oradan:
1. Viral slideshow fotoğraflarını yükle
2. "Trend Analizi Yap" butonuna tıkla
3. "Yeni İçerikler Oluştur" butonuna tıkla
4. Fotoğrafları indir!
""")

print("\n💻 SEÇENEK 2: Terminal (MANUEL)")
print("-" * 60)
print("""
Viral slideshow fotoğrafların varsa:
    python main.py foto1.jpg foto2.jpg foto3.jpg -n 3

Burada:
- foto1.jpg, foto2.jpg = viral slideshow'un fotoğrafları
- -n 3 = 3 farklı varyasyon oluştur
""")

print("\n🧪 SEÇENEK 3: Test Modu (API OLMADAN)")
print("-" * 60)
print("""
API anahtarın yoksa önce test et:
    python example_usage.py

Veya mock mode:
    python main.py test1.jpg test2.jpg --mock
""")

print("\n" + "="*60)
print("📊 Durum Özeti")
print("="*60)

if has_anthropic and has_higgsfield:
    print("\n✅ HER ŞEY HAZIR! Sistemi kullanmaya başlayabilirsin!")
    print("\n🚀 Başlatmak için:")
    print("   streamlit run app.py")
elif has_anthropic:
    print("\n⚠️  ANTHROPIC hazır ama HiggsField API anahtarı eksik")
    print("   Trend analizi yapabilirsin ama görsel üretemezsin")
    print("\n   Sadece analiz için:")
    print("   python main.py foto1.jpg foto2.jpg --analyze-only")
else:
    print("\n❌ API anahtarları eksik!")
    print("\n📝 YAPILACAKLAR:")
    print("   1. .env dosyasını aç")
    print("   2. https://console.anthropic.com/ adresinden Anthropic API key al")
    print("   3. HiggsField API key al")
    print("   4. .env dosyasına yaz")
    print("   5. Bu scripti tekrar çalıştır")
    print("\n💡 Veya test modunda dene:")
    print("   python example_usage.py")

print("\n" + "="*60)
print("❓ Yardım")
print("="*60)
print("""
Daha fazla bilgi için:
- BASIT_KULLANIM.md dosyasını oku
- README.md dosyasını oku
- example_usage.py dosyasını çalıştır

Sorun mu var?
- .env dosyasını kontrol et
- API anahtarlarının doğru olduğundan emin ol
- Python versiyonunun 3.8+ olduğundan emin ol
""")

print("\n" + "="*60)
print("🎬 Haydi başla!")
print("="*60 + "\n")
