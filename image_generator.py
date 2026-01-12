"""
HiggsField Image Generator Integration
Generates realistic images using HiggsField API
"""
import requests
import time
import os
from typing import Dict, List, Optional
from pathlib import Path
from config import Config


class HiggsFieldGenerator:
    """Interface for HiggsField image generation API"""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or Config.HIGGSFIELD_API_KEY
        self.base_url = "https://api.higgsfield.ai/v1"  # Example URL - update with actual
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def generate_image(
        self,
        prompt: str,
        negative_prompt: str = "",
        width: int = None,
        height: int = None,
        num_inference_steps: int = 30,
        guidance_scale: float = 7.5
    ) -> Dict:
        """
        Generate a single image using HiggsField API

        Args:
            prompt: Main image generation prompt
            negative_prompt: Things to avoid in the image
            width: Image width (default from config)
            height: Image height (default from config)
            num_inference_steps: Quality/speed tradeoff
            guidance_scale: How closely to follow prompt

        Returns:
            Dictionary with image URL or data
        """
        width = width or Config.IMAGE_WIDTH
        height = height or Config.IMAGE_HEIGHT

        payload = {
            "prompt": prompt,
            "negative_prompt": negative_prompt,
            "width": width,
            "height": height,
            "num_inference_steps": num_inference_steps,
            "guidance_scale": guidance_scale
        }

        try:
            response = requests.post(
                f"{self.base_url}/generate",
                headers=self.headers,
                json=payload,
                timeout=120
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            print(f"❌ HiggsField API hatası: {e}")
            return {"error": str(e)}

    def generate_slideshow(
        self,
        prompts: List[Dict],
        output_dir: str = None,
        variation_name: str = "variation"
    ) -> List[str]:
        """
        Generate a complete TikTok slideshow

        Args:
            prompts: List of prompt dictionaries
            output_dir: Where to save generated images
            variation_name: Name prefix for this variation

        Returns:
            List of generated image file paths
        """
        output_dir = output_dir or Config.OUTPUT_DIR
        os.makedirs(output_dir, exist_ok=True)

        generated_paths = []

        print(f"\n🎬 {len(prompts)} görsel oluşturuluyor ({variation_name})...")

        for idx, prompt_data in enumerate(prompts):
            print(f"  📸 Görsel {idx + 1}/{len(prompts)} oluşturuluyor...")

            # Get prompt and negative prompt
            main_prompt = prompt_data.get('main_prompt', '')
            negative = ', '.join(prompt_data.get('negative_prompt', []))

            # Generate image
            result = self.generate_image(
                prompt=main_prompt,
                negative_prompt=negative
            )

            if 'error' not in result:
                # Save image
                image_path = self._save_image(
                    result,
                    output_dir,
                    f"{variation_name}_img_{idx + 1}.png"
                )

                if image_path:
                    generated_paths.append(image_path)
                    print(f"    ✅ Kaydedildi: {image_path}")
                else:
                    print(f"    ⚠️ Kaydetme hatası")
            else:
                print(f"    ❌ Oluşturma hatası: {result['error']}")

            # Rate limiting
            time.sleep(2)

        print(f"\n✨ {len(generated_paths)}/{len(prompts)} görsel başarıyla oluşturuldu!")
        return generated_paths

    def _save_image(self, api_response: Dict, output_dir: str, filename: str) -> Optional[str]:
        """Save generated image from API response"""
        try:
            # Different APIs return images differently
            # Adjust based on HiggsField's actual response format

            if 'image_url' in api_response:
                # Download from URL
                image_url = api_response['image_url']
                response = requests.get(image_url, timeout=30)
                response.raise_for_status()
                image_data = response.content

            elif 'image_base64' in api_response:
                # Decode base64
                import base64
                image_data = base64.b64decode(api_response['image_base64'])

            elif 'data' in api_response:
                # Direct binary data
                image_data = api_response['data']

            else:
                print(f"⚠️ Bilinmeyen API yanıt formatı: {api_response.keys()}")
                return None

            # Save to file
            output_path = os.path.join(output_dir, filename)
            with open(output_path, 'wb') as f:
                f.write(image_data)

            return output_path

        except Exception as e:
            print(f"❌ Görsel kaydetme hatası: {e}")
            return None

    def batch_generate_variations(
        self,
        variations: List[Dict],
        output_dir: str = None
    ) -> Dict[str, List[str]]:
        """
        Generate all variations of a viral trend

        Args:
            variations: List of variation dictionaries from PromptGenerator
            output_dir: Output directory

        Returns:
            Dictionary mapping variation IDs to image paths
        """
        output_dir = output_dir or Config.OUTPUT_DIR
        results = {}

        for variation in variations:
            var_id = variation.get('variation_id', 'unknown')
            concept = variation.get('concept', 'Unknown concept')

            print(f"\n{'='*60}")
            print(f"📦 VARYASYON {var_id}: {concept}")
            print(f"{'='*60}")

            prompts = variation.get('prompts', [])
            variation_name = f"variation_{var_id}"

            # Generate slideshow for this variation
            image_paths = self.generate_slideshow(
                prompts=prompts,
                output_dir=output_dir,
                variation_name=variation_name
            )

            results[f"variation_{var_id}"] = image_paths

        return results


class MockHiggsFieldGenerator(HiggsFieldGenerator):
    """Mock generator for testing without API calls"""

    def generate_image(self, prompt: str, negative_prompt: str = "", **kwargs) -> Dict:
        """Mock image generation"""
        print(f"    🎨 MOCK: Generating image with prompt: {prompt[:100]}...")
        time.sleep(0.5)  # Simulate API delay

        return {
            "image_url": "https://placeholder.com/1080x1920",
            "mock": True,
            "prompt": prompt
        }

    def _save_image(self, api_response: Dict, output_dir: str, filename: str) -> Optional[str]:
        """Mock image saving - creates a placeholder file"""
        output_path = os.path.join(output_dir, filename)

        # Create a simple placeholder text file instead of actual image
        with open(output_path + ".txt", 'w') as f:
            f.write(f"Mock image\nPrompt: {api_response.get('prompt', 'N/A')}\n")

        return output_path + ".txt"
