"""
Natural Prompt Generator for Viral TikTok Trends
Generates realistic, authentic-looking prompts that don't appear AI-generated
"""
import anthropic
from typing import List, Dict
import random
from config import Config


class NaturalPromptGenerator:
    """Generates natural, realistic prompts from viral trend analysis"""

    def __init__(self):
        self.client = anthropic.Anthropic(api_key=Config.ANTHROPIC_API_KEY)

    def generate_variations(self, analysis: Dict, num_variations: int = 3) -> List[Dict]:
        """
        Generate multiple variations of prompts based on viral trend analysis

        Args:
            analysis: The trend analysis from ViralTrendAnalyzer
            num_variations: Number of different variations to create

        Returns:
            List of prompt sets, each containing prompts for a slideshow
        """
        print(f"🎨 {num_variations} farklı varyasyon oluşturuluyor...")

        variation_prompt = f"""
        Sana viral bir TikTok slideshow'un analizini verdim. Şimdi senin görevin:

        **AMAÇ**: Bu viral trendi kullanarak, FARKLI ama aynı viral potansiyele sahip içerik promptları oluştur.

        **KRİTİK KURALLAR**:
        1. 🚫 YAPAY ZEKA BELLİ OLMAMALI - Gerçek, doğal fotoğraflar gibi görünmeli
        2. 📱 Telefon kamerası veya amatör çekim estetiği olmalı
        3. 🌅 Doğal ışıklandırma vurgusu (golden hour, natural light, vb)
        4. 🎬 Film grain, slight blur gibi gerçekçi efektler ekle
        5. ❌ "perfect", "professional studio", "digital art" gibi kelimeler ASLA kullanma
        6. ✨ "candid", "authentic", "real moment", "everyday" gibi kelimeler tercih et

        **TREND ANALİZİ**:
        {analysis}

        **GÖREV**:
        {num_variations} FARKLI varyasyon oluştur. Her varyasyon için:
        - {Config.NUM_IMAGES_PER_SLIDESHOW} farklı görsel için prompt yaz
        - Her varyasyon temayı farklı açıdan ele alsın (örn: farklı lokasyon, farklı karakter tipi, farklı sezon, vb)
        - Viral faktörleri koru ama özgün ol
        - Her prompt doğal fotoğrafçılık dili kullanmalı

        **FORMAT** (JSON):
        {{
            "variations": [
                {{
                    "variation_id": 1,
                    "concept": "Bu varyasyonun ana konsepti",
                    "theme_twist": "Orijinal temadan nasıl farklılaştırıldı",
                    "target_vibe": "Hedef atmosfer/duygu",
                    "prompts": [
                        {{
                            "image_number": 1,
                            "main_prompt": "Ana prompt - doğal fotoğrafçılık dili kullan",
                            "style_tags": ["shot on iPhone 15", "golden hour", "natural lighting"],
                            "negative_prompt": ["3d render", "digital art", "artificial"]
                        }},
                        // ... 7 tane görsel için prompt
                    ]
                }},
                // ... {num_variations} varyasyon
            ]
        }}

        **ÖRNEK DOĞAL PROMPTLAR**:
        ✅ "candid shot of a person walking down a rainy city street at dusk, shot on iPhone 14, natural street lighting, slight motion blur, film grain, authentic moment"
        ✅ "golden hour photo of friends laughing at a beach bonfire, warm tones, natural sunlight, shot on smartphone, amateur photography, real life moment"
        ✅ "everyday moment in a cozy coffee shop, soft window lighting, candid smartphone photo, slight blur, warm atmosphere, unedited"

        ❌ "professional studio portrait with perfect lighting"
        ❌ "highly detailed digital art rendering"
        ❌ "3d illustration of a person"

        ŞİMDİ {num_variations} VARYASYON OLUŞTUR!
        """

        # Call Claude API
        message = self.client.messages.create(
            model=Config.CLAUDE_MODEL,
            max_tokens=8000,
            messages=[{
                "role": "user",
                "content": variation_prompt
            }]
        )

        response_text = message.content[0].text

        # Parse JSON response
        import json
        try:
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = response_text[start_idx:end_idx]
                result = json.loads(json_str)
                variations = result.get('variations', [])
            else:
                print("⚠️ JSON parse edilemedi, fallback kullanılıyor")
                variations = self._create_fallback_variations(analysis, num_variations)
        except json.JSONDecodeError as e:
            print(f"⚠️ JSON hatası: {e}, fallback kullanılıyor")
            variations = self._create_fallback_variations(analysis, num_variations)

        print(f"✅ {len(variations)} varyasyon oluşturuldu!")
        return variations

    def _create_fallback_variations(self, analysis: Dict, num_variations: int) -> List[Dict]:
        """Fallback variation generator if JSON parsing fails"""
        variations = []

        # Get natural keywords
        natural_base = random.sample(Config.NATURAL_KEYWORDS, 3)

        for i in range(num_variations):
            variation = {
                "variation_id": i + 1,
                "concept": f"Variation {i+1} based on trend",
                "theme_twist": "Alternative take on viral trend",
                "prompts": []
            }

            for j in range(Config.NUM_IMAGES_PER_SLIDESHOW):
                prompt = {
                    "image_number": j + 1,
                    "main_prompt": f"candid moment, natural lighting, {', '.join(natural_base)}",
                    "style_tags": natural_base,
                    "negative_prompt": Config.ANTI_AI_KEYWORDS[:5]
                }
                variation["prompts"].append(prompt)

            variations.append(variation)

        return variations

    def enhance_prompt_for_higgsfield(self, prompt_data: Dict) -> str:
        """
        Convert prompt data to HiggsField-optimized format

        Args:
            prompt_data: Single prompt dictionary

        Returns:
            Formatted prompt string for HiggsField
        """
        main = prompt_data.get('main_prompt', '')
        style_tags = prompt_data.get('style_tags', [])

        # Combine into one coherent prompt
        full_prompt = f"{main}"

        if style_tags:
            # Add style tags naturally
            full_prompt += f", {', '.join(style_tags)}"

        # Add quality boosters (but keep it natural)
        full_prompt += ", high quality, realistic, natural colors"

        return full_prompt

    def get_negative_prompt(self, prompt_data: Dict) -> str:
        """Get negative prompt from prompt data"""
        negative = prompt_data.get('negative_prompt', Config.ANTI_AI_KEYWORDS)
        return ', '.join(negative)


class PromptOptimizer:
    """Additional prompt optimization utilities"""

    @staticmethod
    def add_natural_imperfections(prompt: str) -> str:
        """Add natural imperfections to make images look more authentic"""
        imperfections = [
            "slight grain",
            "natural noise",
            "subtle motion blur",
            "soft focus",
            "lens flare",
            "natural vignette"
        ]

        selected = random.sample(imperfections, random.randint(1, 2))
        return f"{prompt}, {', '.join(selected)}"

    @staticmethod
    def add_device_context(prompt: str) -> str:
        """Add device shooting context"""
        devices = [
            "shot on iPhone 15 Pro",
            "shot on iPhone 14",
            "smartphone photography",
            "mobile phone camera",
            "shot on Samsung Galaxy S24"
        ]

        device = random.choice(devices)
        return f"{prompt}, {device}"

    @staticmethod
    def add_lighting_context(prompt: str, time_of_day: str = None) -> str:
        """Add natural lighting context"""
        if not time_of_day:
            time_of_day = random.choice(['morning', 'golden hour', 'afternoon', 'dusk', 'evening'])

        lighting_map = {
            'morning': 'soft morning light, natural daylight',
            'golden hour': 'golden hour lighting, warm sunset glow',
            'afternoon': 'bright natural daylight, clear skies',
            'dusk': 'dusk lighting, blue hour, fading light',
            'evening': 'evening ambient light, city lights'
        }

        lighting = lighting_map.get(time_of_day, 'natural lighting')
        return f"{prompt}, {lighting}"
