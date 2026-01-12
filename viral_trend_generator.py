"""
Viral TikTok Trend Generator
Viral slideshow'ları analiz edip doğal görünümlü varyasyonlar üretir
"""

import os
import base64
import json
from typing import List, Dict, Optional
from pathlib import Path
import anthropic
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn
from prompt_templates import TrendVariationEngine, create_higgsfield_optimized_prompt
from config import MODEL_NAME, ANTHROPIC_API_KEY, DEFAULT_SLIDESHOW_COUNT

console = Console()


class ViralTrendAnalyzer:
    """Viral TikTok trendlerini analiz eder"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or ANTHROPIC_API_KEY
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY gerekli! .env dosyasında veya parametre olarak belirtin.")

        self.client = anthropic.Anthropic(api_key=self.api_key)
        self.model = MODEL_NAME

    def analyze_slideshow(self, image_paths: List[str]) -> Dict:
        """
        Viral slideshow'u analiz eder

        Args:
            image_paths: Slideshow görsellerinin yol listesi

        Returns:
            Trend analizi (tema, mood, visual elements, vb.)
        """

        console.print("\n[bold cyan]📸 Viral Slideshow Analiz Ediliyor...[/bold cyan]\n")

        # Görselleri base64'e çevir
        image_contents = []
        for img_path in image_paths:
            try:
                with open(img_path, "rb") as f:
                    img_data = base64.standard_b64encode(f.read()).decode("utf-8")
                    # Dosya uzantısından media type belirle
                    ext = Path(img_path).suffix.lower()
                    media_type = self._get_media_type(ext)
                    image_contents.append({
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": img_data
                        }
                    })
            except Exception as e:
                console.print(f"[red]Görsel yüklenemedi ({img_path}): {e}[/red]")
                continue

        if not image_contents:
            raise ValueError("Hiçbir görsel yüklenemedi!")

        # Analiz promptu
        analysis_prompt = """
        Bu viral TikTok slideshow'unu detaylı analiz et:

        1. **Ana Tema**: Bu slideshow ne hakkında? (lifestyle, fashion, travel, vlog, transformation, vb.)
        2. **Mood/Atmosfer**: Genel his nedir? (energetic, calm, dramatic, casual, vb.)
        3. **Görsel Elementler**: Hangi objeler, renkler, mekanlar öne çıkıyor?
        4. **Çekim Stili**: Fotoğraf stili nedir? (candid, posed, professional, smartphone, vb.)
        5. **Işıklandırma**: Nasıl bir ışık kullanılmış? (natural light, golden hour, indoor, vb.)
        6. **Renk Paleti**: Dominant renkler neler?
        7. **Kompozisyon**: Kareler nasıl? (close-up, wide, portrait, vb.)
        8. **Viral Faktörler**: Neden viral olmuş olabilir? Ne dikkat çekici?
        9. **Target Audience**: Kimler için çekilmiş gibi?
        10. **Story Flow**: Slideshow'daki hikaye akışı nasıl ilerliyor?

        JSON formatında detaylı yanıt ver:
        {
            "theme": "ana tema",
            "mood": "genel mood",
            "visual_elements": ["element1", "element2", ...],
            "photography_style": "çekim stili",
            "lighting": "ışıklandırma",
            "color_palette": ["renk1", "renk2", ...],
            "composition_types": ["tip1", "tip2", ...],
            "viral_factors": ["faktör1", "faktör2", ...],
            "target_audience": "hedef kitle",
            "story_flow": "hikaye akışı açıklaması",
            "overall_vibe": "genel vibe",
            "recommendation_for_variation": "nasıl varyasyon yapılabilir"
        }
        """

        # Claude'a gönder
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console
        ) as progress:
            task = progress.add_task("Claude Vision analiz yapıyor...", total=None)

            try:
                response = self.client.messages.create(
                    model=self.model,
                    max_tokens=2000,
                    messages=[
                        {
                            "role": "user",
                            "content": [
                                *image_contents,
                                {
                                    "type": "text",
                                    "text": analysis_prompt
                                }
                            ]
                        }
                    ]
                )

                progress.update(task, completed=True)

                # JSON'u parse et
                analysis_text = response.content[0].text

                # JSON'u bul ve parse et
                try:
                    # Eğer markdown code block içindeyse çıkar
                    if "```json" in analysis_text:
                        analysis_text = analysis_text.split("```json")[1].split("```")[0].strip()
                    elif "```" in analysis_text:
                        analysis_text = analysis_text.split("```")[1].split("```")[0].strip()

                    analysis = json.loads(analysis_text)
                except json.JSONDecodeError:
                    # Fallback: raw text
                    analysis = {
                        "theme": "lifestyle",
                        "mood": "casual",
                        "visual_elements": [],
                        "raw_analysis": analysis_text
                    }

                return analysis

            except Exception as e:
                console.print(f"[red]Analiz hatası: {e}[/red]")
                raise

    def _get_media_type(self, extension: str) -> str:
        """Dosya uzantısından media type belirler"""
        media_types = {
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".png": "image/png",
            ".gif": "image/gif",
            ".webp": "image/webp"
        }
        return media_types.get(extension, "image/jpeg")


class ViralTrendGenerator:
    """Viral trendlerden yeni içerik üretir"""

    def __init__(self, api_key: Optional[str] = None):
        self.analyzer = ViralTrendAnalyzer(api_key)
        self.variation_engine = TrendVariationEngine()

    def generate_from_viral(
        self,
        image_paths: List[str],
        output_count: int = DEFAULT_SLIDESHOW_COUNT
    ) -> Dict:
        """
        Viral slideshow'dan yeni içerik promptları üretir

        Args:
            image_paths: Viral slideshow görselleri
            output_count: Kaç slide üretileceği

        Returns:
            Analiz ve promptlar
        """

        # 1. Viral slideshow'u analiz et
        analysis = self.analyzer.analyze_slideshow(image_paths)

        # Analiz sonuçlarını göster
        self._display_analysis(analysis)

        # 2. Varyasyon promptları oluştur
        console.print("\n[bold cyan]✨ Doğal Görünümlü Varyasyonlar Oluşturuluyor...[/bold cyan]\n")

        variations = self.variation_engine.generate_variation_prompts(
            original_analysis=analysis,
            variation_count=output_count
        )

        # 3. Higgsfield için optimize et
        optimized_prompts = []
        for var in variations:
            optimized = create_higgsfield_optimized_prompt(var["prompt"])
            optimized_prompts.append({
                **var,
                "higgsfield_prompt": optimized
            })

        return {
            "analysis": analysis,
            "variations": optimized_prompts,
            "total_slides": output_count
        }

    def _display_analysis(self, analysis: Dict):
        """Analiz sonuçlarını güzel formatta gösterir"""

        # Ana bilgiler
        info_table = Table(title="🎯 Viral Trend Analizi", show_header=False, box=None)
        info_table.add_column("Key", style="cyan bold")
        info_table.add_column("Value", style="green")

        info_table.add_row("Tema", analysis.get("theme", "N/A"))
        info_table.add_row("Mood", analysis.get("mood", "N/A"))
        info_table.add_row("Vibe", analysis.get("overall_vibe", "N/A"))
        info_table.add_row("Çekim Stili", analysis.get("photography_style", "N/A"))
        info_table.add_row("Işıklandırma", analysis.get("lighting", "N/A"))

        console.print(info_table)

        # Görsel elementler
        if analysis.get("visual_elements"):
            console.print("\n[bold cyan]📋 Görsel Elementler:[/bold cyan]")
            for elem in analysis["visual_elements"]:
                console.print(f"  • {elem}")

        # Viral faktörler
        if analysis.get("viral_factors"):
            console.print("\n[bold cyan]🔥 Viral Faktörler:[/bold cyan]")
            for factor in analysis["viral_factors"]:
                console.print(f"  • {factor}")

        # Öneri
        if analysis.get("recommendation_for_variation"):
            console.print(Panel(
                analysis["recommendation_for_variation"],
                title="💡 Varyasyon Önerisi",
                border_style="yellow"
            ))

    def save_results(self, results: Dict, output_file: str = "viral_prompts.json"):
        """Sonuçları dosyaya kaydeder"""

        output_path = Path(output_file)

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        console.print(f"\n[green]✅ Sonuçlar kaydedildi: {output_path}[/green]")

        return output_path

    def display_prompts(self, variations: List[Dict]):
        """Üretilen promptları güzel formatta gösterir"""

        console.print("\n[bold cyan]📝 Üretilen Promptlar (Higgsfield için)[/bold cyan]\n")

        for var in variations:
            # Panel başlığı
            title = f"Slide {var['slide_number']}/{len(variations)} - {var['strategy'].upper()}"

            # İçerik
            content = f"""[bold]Açıklama:[/bold] {var['description']}
[bold]Mood:[/bold] {var['mood']}

[bold yellow]Prompt:[/bold yellow]
{var['higgsfield_prompt']['positive_prompt']}

[bold red]Negative Prompt:[/bold red]
{var['higgsfield_prompt']['negative_prompt']}

[bold cyan]💡 İpucu:[/bold cyan] {var['tips']}

[bold green]⚙️ Önerilen Ayarlar:[/bold green]
• Aspect Ratio: {var['higgsfield_prompt']['settings_recommendation']['aspect_ratio']}
• Quality: {var['higgsfield_prompt']['settings_recommendation']['quality']}
• Style: {var['higgsfield_prompt']['settings_recommendation']['style']}
• Guidance Scale: {var['higgsfield_prompt']['settings_recommendation']['guidance_scale']}
"""

            console.print(Panel(content, title=title, border_style="blue"))
            console.print()


def main():
    """Ana fonksiyon - CLI kullanımı için"""

    import sys

    console.print(Panel.fit(
        "[bold cyan]🚀 Viral TikTok Trend Generator[/bold cyan]\n"
        "Viral slideshow'lardan doğal görünümlü içerik promptları üret",
        border_style="cyan"
    ))

    # Kullanım kontrolü
    if len(sys.argv) < 2:
        console.print("\n[yellow]Kullanım:[/yellow]")
        console.print("  python viral_trend_generator.py <görsel1> <görsel2> <görsel3> ...")
        console.print("\n[yellow]Örnek:[/yellow]")
        console.print("  python viral_trend_generator.py slide1.jpg slide2.jpg slide3.jpg")
        console.print("\n[yellow]veya klasör:[/yellow]")
        console.print("  python viral_trend_generator.py ./viral_slides/")
        return

    # Görselleri topla
    image_paths = []
    for arg in sys.argv[1:]:
        path = Path(arg)

        if path.is_dir():
            # Klasördeki tüm görselleri al
            for ext in ["*.jpg", "*.jpeg", "*.png", "*.webp"]:
                image_paths.extend(sorted(path.glob(ext)))
        elif path.is_file():
            image_paths.append(path)

    if not image_paths:
        console.print("[red]Hiçbir görsel bulunamadı![/red]")
        return

    image_paths = [str(p) for p in image_paths]
    console.print(f"\n[green]✓ {len(image_paths)} görsel bulundu[/green]\n")

    # Generator oluştur
    try:
        generator = ViralTrendGenerator()

        # Promptları üret
        results = generator.generate_from_viral(
            image_paths=image_paths,
            output_count=DEFAULT_SLIDESHOW_COUNT
        )

        # Promptları göster
        generator.display_prompts(results["variations"])

        # Sonuçları kaydet
        output_file = generator.save_results(results)

        console.print(Panel(
            f"[green]✅ Tamamlandı![/green]\n\n"
            f"Toplam {results['total_slides']} slide için prompt oluşturuldu.\n"
            f"Sonuçlar: [cyan]{output_file}[/cyan]\n\n"
            f"[yellow]Şimdi ne yapmalısın?[/yellow]\n"
            f"1. viral_prompts.json dosyasını aç\n"
            f"2. Her slide için 'positive_prompt' kısmını kopyala\n"
            f"3. Higgsfield'a yapıştır ve üret\n"
            f"4. TikTok slideshow yap ve viral ol! 🚀",
            title="🎉 Başarılı",
            border_style="green"
        ))

    except Exception as e:
        console.print(f"\n[red]❌ Hata: {e}[/red]")
        raise


if __name__ == "__main__":
    main()
