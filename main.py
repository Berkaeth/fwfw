"""
Viral TikTok Trend Generator - Main Application
Command-line interface for generating viral TikTok content
"""
import argparse
import json
import os
from pathlib import Path
from typing import List

from config import Config
from analyzer import ViralTrendAnalyzer
from prompt_generator import NaturalPromptGenerator, PromptOptimizer
from image_generator import HiggsFieldGenerator, MockHiggsFieldGenerator


class TrendGenerator:
    """Main application class"""

    def __init__(self, use_mock: bool = False):
        """
        Initialize the trend generator

        Args:
            use_mock: Use mock image generator (for testing without API)
        """
        print("🚀 Viral TikTok Trend Generator başlatılıyor...")

        # Validate config
        try:
            Config.validate()
        except ValueError as e:
            print(f"⚠️ Konfigürasyon hatası: {e}")
            print("💡 .env dosyasını kontrol et ve API anahtarlarını ekle")
            if use_mock:
                print("🔧 Mock mode kullanılıyor, devam ediliyor...")
            else:
                raise

        # Initialize modules
        self.analyzer = ViralTrendAnalyzer()
        self.prompt_generator = NaturalPromptGenerator()

        if use_mock:
            print("🔧 MOCK MODE: Gerçek API çağrıları yapılmayacak")
            self.image_generator = MockHiggsFieldGenerator()
        else:
            self.image_generator = HiggsFieldGenerator()

        print("✅ Sistem hazır!\n")

    def process_viral_trend(
        self,
        image_paths: List[str],
        num_variations: int = 3,
        output_dir: str = None
    ) -> dict:
        """
        Complete workflow: analyze viral trend and generate new variations

        Args:
            image_paths: List of images from viral TikTok slideshow
            num_variations: Number of variations to generate
            output_dir: Output directory for generated content

        Returns:
            Results dictionary
        """
        output_dir = output_dir or Config.OUTPUT_DIR

        print("="*70)
        print("🎯 VİRAL TREND GENERATİON BAŞLIYOR")
        print("="*70)

        # Step 1: Analyze viral trend
        print("\n📊 ADIM 1: Viral Trend Analizi")
        print("-" * 70)
        analysis = self.analyzer.analyze_slideshow(image_paths)

        print("\n📝 Analiz Özeti:")
        print(json.dumps(analysis, indent=2, ensure_ascii=False)[:500] + "...\n")

        # Step 2: Generate prompt variations
        print("\n🎨 ADIM 2: Doğal Prompt Varyasyonları Oluşturma")
        print("-" * 70)
        variations = self.prompt_generator.generate_variations(
            analysis,
            num_variations=num_variations
        )

        print(f"\n✅ {len(variations)} varyasyon hazır:")
        for var in variations:
            var_id = var.get('variation_id', '?')
            concept = var.get('concept', 'N/A')
            print(f"  • Varyasyon {var_id}: {concept}")

        # Step 3: Generate images
        print("\n\n🎬 ADIM 3: Görsel Oluşturma")
        print("-" * 70)
        generated_images = self.image_generator.batch_generate_variations(
            variations,
            output_dir=output_dir
        )

        # Save results summary
        results = {
            "analysis": analysis,
            "variations": variations,
            "generated_images": generated_images,
            "total_images": sum(len(imgs) for imgs in generated_images.values())
        }

        results_file = os.path.join(output_dir, "generation_results.json")
        with open(results_file, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        print(f"\n✅ Sonuçlar kaydedildi: {results_file}")

        # Final summary
        print("\n" + "="*70)
        print("🎉 TAMAMLANDI!")
        print("="*70)
        print(f"📊 Toplam {results['total_images']} görsel oluşturuldu")
        print(f"📁 Çıktı klasörü: {output_dir}")
        print("="*70 + "\n")

        return results


def main():
    """Command-line interface"""
    parser = argparse.ArgumentParser(
        description="Viral TikTok Trend Generator - Doğal görünümlü viral içerikler oluştur"
    )

    parser.add_argument(
        'images',
        nargs='+',
        help='Viral slideshow görsellerinin yolları (6-7 görsel)'
    )

    parser.add_argument(
        '-n', '--num-variations',
        type=int,
        default=3,
        help='Kaç farklı varyasyon oluşturulacak (varsayılan: 3)'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        default=Config.OUTPUT_DIR,
        help='Çıktı klasörü (varsayılan: generated_images/)'
    )

    parser.add_argument(
        '--mock',
        action='store_true',
        help='Mock mode - API çağrıları yapmadan test et'
    )

    parser.add_argument(
        '--analyze-only',
        action='store_true',
        help='Sadece analiz yap, görsel oluşturma'
    )

    args = parser.parse_args()

    # Validate images
    for img_path in args.images:
        if not os.path.exists(img_path):
            print(f"❌ Hata: Görsel bulunamadı: {img_path}")
            return 1

    # Initialize generator
    generator = TrendGenerator(use_mock=args.mock)

    if args.analyze_only:
        # Only analyze
        print("📊 Sadece analiz modu")
        analysis = generator.analyzer.analyze_slideshow(args.images)
        print("\n📝 ANALIZ SONUCU:")
        print(json.dumps(analysis, indent=2, ensure_ascii=False))
        return 0

    # Full process
    try:
        results = generator.process_viral_trend(
            image_paths=args.images,
            num_variations=args.num_variations,
            output_dir=args.output
        )
        return 0

    except Exception as e:
        print(f"\n❌ HATA: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == '__main__':
    exit(main())
