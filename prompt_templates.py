"""
Viral TikTok Trend Generator - Prompt Templates
Doğal, gerçekçi görünümlü promptlar oluşturur
"""

import random
from typing import Dict, List
from config import (
    PHOTOGRAPHY_STYLES,
    LIGHTING_CONDITIONS,
    CAMERA_QUALITIES,
    NATURAL_ELEMENTS
)


class NaturalPromptGenerator:
    """Yapay zeka belli olmayan, doğal fotoğraf promptları oluşturur"""

    def __init__(self):
        self.avoid_keywords = [
            "AI generated",
            "digital art",
            "3D render",
            "CGI",
            "hyperrealistic",
            "perfect",
            "flawless",
            "studio lighting",
            "professional studio"
        ]

    def create_natural_prompt(
        self,
        base_description: str,
        style_hint: str = "",
        mood: str = "",
        variation_type: str = "similar_vibe"
    ) -> str:
        """
        Doğal görünümlü prompt oluşturur

        Args:
            base_description: Temel sahne tanımı
            style_hint: Stil ipucu
            mood: Mood/atmosfer
            variation_type: Varyasyon stratejisi
        """

        # Random doğal elementler seç
        photo_style = random.choice(PHOTOGRAPHY_STYLES)
        lighting = random.choice(LIGHTING_CONDITIONS)
        camera = random.choice(CAMERA_QUALITIES)
        natural_element = random.choice(NATURAL_ELEMENTS)

        # Prompt parçalarını oluştur
        parts = []

        # Ana sahne
        parts.append(base_description)

        # Stil ve mood ekle
        if style_hint:
            parts.append(style_hint)
        if mood:
            parts.append(f"{mood} atmosphere")

        # Fotoğrafçılık detayları
        parts.append(photo_style)
        parts.append(lighting)
        parts.append(camera)
        parts.append(natural_element)

        # Gerçekçilik vurguları
        parts.append("authentic setting")
        parts.append("real photograph")
        parts.append("not AI generated")

        # Birleştir
        prompt = ", ".join(parts)

        return prompt

    def add_composition_details(self, prompt: str, composition_type: str = "medium shot") -> str:
        """Kompozisyon detayları ekler"""

        compositions = {
            "close_up": "close-up shot, intimate framing, shallow depth of field",
            "medium_shot": "medium shot, balanced composition, natural framing",
            "wide_shot": "wide shot, environmental context, spacious framing",
            "detail_shot": "detail shot, focused on specific element, artistic framing",
            "portrait": "portrait orientation, vertical composition, TikTok format"
        }

        composition = compositions.get(composition_type, compositions["medium_shot"])
        return f"{prompt}, {composition}"

    def add_authenticity_markers(self, prompt: str) -> str:
        """Gerçekçilik işaretleyicileri ekler"""

        markers = [
            "natural imperfections",
            "realistic textures",
            "genuine expression",
            "candid moment",
            "everyday life aesthetic",
            "relatable content",
            "authentic vibe"
        ]

        selected_markers = random.sample(markers, 2)
        return f"{prompt}, {', '.join(selected_markers)}"


class TrendVariationEngine:
    """Viral trendleri farklılaştırma motoru"""

    def __init__(self):
        self.prompt_gen = NaturalPromptGenerator()

    def generate_variation_prompts(
        self,
        original_analysis: Dict,
        variation_count: int = 7
    ) -> List[Dict[str, str]]:
        """
        Orijinal analizi temel alarak varyasyon promptları oluşturur

        Args:
            original_analysis: Orijinal slideshow'un analizi
            variation_count: Kaç varyasyon üretileceği

        Returns:
            Her biri için prompt, description ve tips içeren liste
        """

        variations = []
        base_theme = original_analysis.get("theme", "lifestyle content")
        base_mood = original_analysis.get("mood", "casual")
        visual_elements = original_analysis.get("visual_elements", [])

        for i in range(variation_count):
            # Her slide için farklı bir yaklaşım
            variation_strategy = self._select_strategy(i, variation_count)

            # Varyasyon oluştur
            variation = self._create_variation(
                base_theme=base_theme,
                base_mood=base_mood,
                visual_elements=visual_elements,
                strategy=variation_strategy,
                slide_number=i + 1
            )

            variations.append(variation)

        return variations

    def _select_strategy(self, index: int, total: int) -> str:
        """Slide numarasına göre strateji seçer"""

        # İlk slide: hook/dikkat çekici
        if index == 0:
            return "attention_grabber"

        # Son slide: conclusion/CTA
        elif index == total - 1:
            return "conclusion"

        # Orta slideler: story telling
        else:
            strategies = ["build_up", "variation", "detail_focus", "mood_shift"]
            return random.choice(strategies)

    def _create_variation(
        self,
        base_theme: str,
        base_mood: str,
        visual_elements: List[str],
        strategy: str,
        slide_number: int
    ) -> Dict[str, str]:
        """Tek bir varyasyon oluşturur"""

        # Strateji bazlı değişiklikler
        if strategy == "attention_grabber":
            description = f"Opening shot: {base_theme}, eye-catching moment"
            mood = "energetic and engaging"
            composition = "close_up"

        elif strategy == "conclusion":
            description = f"Final moment: {base_theme}, satisfying ending"
            mood = "complete and conclusive"
            composition = "medium_shot"

        elif strategy == "mood_shift":
            description = f"{base_theme}, transitional moment"
            mood = self._shift_mood(base_mood)
            composition = "wide_shot"

        elif strategy == "detail_focus":
            if visual_elements:
                element = random.choice(visual_elements)
                description = f"Detail shot: {element}, {base_theme} context"
            else:
                description = f"Detail from {base_theme}"
            mood = "intimate and focused"
            composition = "detail_shot"

        else:  # build_up, variation
            description = f"{base_theme}, story progression"
            mood = base_mood
            composition = "medium_shot"

        # Doğal prompt oluştur
        base_prompt = self.prompt_gen.create_natural_prompt(
            base_description=description,
            mood=mood,
            variation_type=strategy
        )

        # Kompozisyon ekle
        final_prompt = self.prompt_gen.add_composition_details(
            base_prompt,
            composition
        )

        # Gerçekçilik ekle
        final_prompt = self.prompt_gen.add_authenticity_markers(final_prompt)

        return {
            "slide_number": slide_number,
            "prompt": final_prompt,
            "description": description,
            "mood": mood,
            "strategy": strategy,
            "tips": self._generate_tips(strategy)
        }

    def _shift_mood(self, base_mood: str) -> str:
        """Mood'u hafifçe değiştirir"""

        mood_variations = {
            "casual": ["relaxed", "comfortable", "easy-going"],
            "energetic": ["vibrant", "dynamic", "lively"],
            "calm": ["peaceful", "serene", "tranquil"],
            "dramatic": ["intense", "powerful", "striking"]
        }

        if base_mood in mood_variations:
            return random.choice(mood_variations[base_mood])

        return base_mood

    def _generate_tips(self, strategy: str) -> str:
        """Strateji bazlı ipuçları oluşturur"""

        tips_map = {
            "attention_grabber": "İlk 0.5 saniyede dikkat çekmeli. Parlak renkler veya ilginç açı kullan.",
            "conclusion": "Tatmin edici bir sonla bitir. Viewer'ın 'ah güzeldi' demesini sağla.",
            "mood_shift": "Geçiş anı. Müzikle senkronize olmalı.",
            "detail_focus": "Küçük ama önemli bir detay göster. Yakın plan etkili olur.",
            "build_up": "Hikayeyi ilerlet. Momentum koru.",
            "variation": "Benzer ama farklı açı. Monotonluğu kır."
        }

        return tips_map.get(strategy, "Doğal ve akıcı olmalı.")


def create_higgsfield_optimized_prompt(base_prompt: str) -> str:
    """
    Higgsfield AI için optimize edilmiş prompt oluşturur
    """

    # Higgsfield için özel optimizasyonlar
    optimizations = [
        "photorealistic",
        "8k quality",
        "highly detailed",
        "professional photography",
        "natural colors"
    ]

    # Negatif promptlar (bunlardan kaçın)
    negative_elements = [
        "cartoon",
        "anime",
        "painting",
        "sketch",
        "artificial",
        "CGI",
        "3D render"
    ]

    optimized = f"{base_prompt}, {', '.join(optimizations)}"

    return {
        "positive_prompt": optimized,
        "negative_prompt": ", ".join(negative_elements),
        "settings_recommendation": {
            "style": "photorealistic",
            "quality": "high",
            "aspect_ratio": "9:16",  # TikTok format
            "guidance_scale": 7.5
        }
    }
