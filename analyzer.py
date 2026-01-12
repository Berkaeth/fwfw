"""
Viral TikTok Slideshow Analyzer
Analyzes viral TikTok slideshows to understand trends, aesthetics, and patterns
"""
import base64
import anthropic
from pathlib import Path
from typing import List, Dict
from config import Config


class ViralTrendAnalyzer:
    """Analyzes viral TikTok slideshows to extract key elements"""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)

    def encode_image(self, image_path: str) -> tuple:
        """Encode image to base64 for Claude API"""
        with open(image_path, "rb") as image_file:
            image_data = base64.standard_b64encode(image_file.read()).decode("utf-8")

        # Detect media type
        suffix = Path(image_path).suffix.lower()
        media_type_map = {
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.png': 'image/png',
            '.gif': 'image/gif',
            '.webp': 'image/webp'
        }
        media_type = media_type_map.get(suffix, 'image/jpeg')

        return image_data, media_type

    def analyze_slideshow(self, image_paths: List[str]) -> Dict:
        """
        Analyze a viral TikTok slideshow

        Args:
            image_paths: List of image file paths from the viral slideshow

        Returns:
            Dictionary containing analysis results
        """
        print(f"📊 {len(image_paths)} görsel analiz ediliyor...")

        # Prepare images for Claude
        image_content = []
        for idx, img_path in enumerate(image_paths):
            image_data, media_type = self.encode_image(img_path)
            image_content.append({
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": media_type,
                    "data": image_data,
                }
            })

        # Analysis prompt
        analysis_prompt = """
        Bu viral TikTok slideshow'unu detaylı analiz et. Şunları belirle:

        1. **ANA TEMA & KONSEPT**: Ne anlatıyor? Duygusal ton nedir?
        2. **GÖRSELLEŞTİRME STİLİ**:
           - Fotoğraf çekim tarzı (candid/posed/aesthetic)
           - Işıklandırma (doğal/golden hour/gece/neon vb)
           - Renk paleti ve filtreler
           - Kompozisyon özellikleri
        3. **VİRAL FAKTÖRLER**: Neden viral olmuş? Ne çekici?
        4. **DETAYLAR**:
           - Lokasyon/mekan tipleri
           - İnsan/obje/hayvan vb unsurlar
           - Giyim/aksesuar stilleri
           - Atmosfer ve mood
        5. **TEKNİK ÖZELLİKLER**:
           - Kamera açıları
           - Derinlik, bokeh, blur kullanımı
           - Hareket/statik
           - Çekim cihazı tahminleri (telefon/DSLR/vb)

        ÖNEMLİ: Bu analizi kullanarak, aynı viral potansiyele sahip ama FARKLI içerik üretmek için bilgi toplayacağız.
        Yapay zeka belli olmayacak, gerçek fotoğraflar gibi görünecek.

        JSON formatında yanıt ver:
        {
            "theme": "tema açıklaması",
            "emotional_tone": "duygusal ton",
            "style": {
                "photography_type": "tip",
                "lighting": "ışıklandırma",
                "color_palette": ["renk1", "renk2"],
                "composition": "kompozisyon özellikleri"
            },
            "viral_factors": ["faktör1", "faktör2"],
            "elements": {
                "locations": ["mekan1", "mekan2"],
                "subjects": ["unsur1", "unsur2"],
                "clothing_style": "stil",
                "atmosphere": "atmosfer"
            },
            "technical": {
                "camera_angles": ["açı1", "açı2"],
                "depth_effects": "derinlik kullanımı",
                "motion": "hareket türü",
                "device": "tahmin edilen cihaz"
            },
            "summary": "genel özet"
        }
        """

        # Call Claude API
        message = self.client.messages.create(
            model=Config.CLAUDE_MODEL,
            max_tokens=4096,
            messages=[{
                "role": "user",
                "content": image_content + [{
                    "type": "text",
                    "text": analysis_prompt
                }]
            }]
        )

        # Extract response
        response_text = message.content[0].text

        # Parse JSON (basic parsing, can be improved)
        import json
        try:
            # Find JSON in response
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = response_text[start_idx:end_idx]
                analysis = json.loads(json_str)
            else:
                # If no JSON found, create structured response
                analysis = {
                    "summary": response_text,
                    "raw_response": response_text
                }
        except json.JSONDecodeError:
            analysis = {
                "summary": response_text,
                "raw_response": response_text
            }

        print("✅ Analiz tamamlandı!")
        return analysis

    def quick_analyze(self, image_path: str) -> str:
        """Quick analysis of a single image for testing"""
        image_data, media_type = self.encode_image(image_path)

        message = self.client.messages.create(
            model=Config.CLAUDE_MODEL,
            max_tokens=1024,
            messages=[{
                "role": "user",
                "content": [{
                    "type": "image",
                    "source": {
                        "type": "base64",
                        "media_type": media_type,
                        "data": image_data,
                    }
                }, {
                    "type": "text",
                    "text": "Bu görseli kısaca tanımla (stil, ışıklandırma, tema, atmosfer)"
                }]
            }]
        )

        return message.content[0].text
