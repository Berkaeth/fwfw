#!/usr/bin/env python3
"""
Hızlı kullanım için basitleştirilmiş script
"""

import sys
from pathlib import Path
from viral_trend_generator import ViralTrendGenerator
from rich.console import Console
from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel

console = Console()


def main():
    console.print(Panel.fit(
        "[bold cyan]🚀 Viral TikTok Trend Generator[/bold cyan]\n"
        "[yellow]Hızlı Mod - Kolayca Prompt Üret![/yellow]",
        border_style="cyan"
    ))

    # Klasör veya dosya sor
    console.print("\n[cyan]Viral slideshow görsellerini nereden almalıyım?[/cyan]")
    source = Prompt.ask(
        "Klasör yolu veya dosya yolları (virgülle ayır)",
        default="./viral_slides"
    )

    # Görselleri topla
    image_paths = []

    if "," in source:
        # Virgülle ayrılmış dosyalar
        paths = [p.strip() for p in source.split(",")]
        for p in paths:
            path = Path(p)
            if path.exists():
                image_paths.append(str(path))
    else:
        # Tek klasör veya dosya
        path = Path(source)
        if path.is_dir():
            for ext in ["*.jpg", "*.jpeg", "*.png", "*.webp", "*.JPG", "*.JPEG", "*.PNG"]:
                image_paths.extend(sorted(path.glob(ext)))
        elif path.is_file():
            image_paths.append(path)

    if not image_paths:
        console.print("[red]❌ Hiçbir görsel bulunamadı![/red]")
        return

    image_paths = [str(p) for p in image_paths]
    console.print(f"[green]✓ {len(image_paths)} görsel bulundu[/green]")

    # Kaç slide istiyorsun?
    slide_count = IntPrompt.ask(
        "\n[cyan]Kaç slide üretmek istiyorsun?[/cyan]",
        default=7
    )

    # Çıktı dosyası
    output_file = Prompt.ask(
        "\n[cyan]Sonuçlar nereye kaydedilsin?[/cyan]",
        default="viral_prompts.json"
    )

    try:
        # Generator oluştur ve çalıştır
        console.print("\n[yellow]⏳ İşleniyor...[/yellow]\n")

        generator = ViralTrendGenerator()
        results = generator.generate_from_viral(
            image_paths=image_paths,
            output_count=slide_count
        )

        # Sonuçları göster
        generator.display_prompts(results["variations"])

        # Kaydet
        generator.save_results(results, output_file)

        console.print(Panel(
            f"[green]✅ Başarıyla tamamlandı![/green]\n\n"
            f"📁 Dosya: [cyan]{output_file}[/cyan]\n"
            f"📊 Toplam: [yellow]{slide_count}[/yellow] slide\n\n"
            f"[bold yellow]Sonraki Adımlar:[/bold yellow]\n"
            f"1. {output_file} dosyasını aç\n"
            f"2. Her slide için positive_prompt'u kopyala\n"
            f"3. Higgsfield'a yapıştır\n"
            f"4. Ayarları uygula (9:16 ratio, photorealistic style)\n"
            f"5. Üret ve TikTok'ta paylaş! 🚀",
            title="🎉 Tamamlandı",
            border_style="green"
        ))

    except Exception as e:
        console.print(f"\n[red]❌ Hata oluştu: {e}[/red]")
        import traceback
        console.print(traceback.format_exc())


if __name__ == "__main__":
    main()
