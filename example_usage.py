"""
Example Usage of Viral TikTok Trend Generator
Demonstrates how to use the system programmatically
"""
from config import Config
from analyzer import ViralTrendAnalyzer
from prompt_generator import NaturalPromptGenerator, PromptOptimizer
from image_generator import MockHiggsFieldGenerator
import json


def example_1_analyze_only():
    """Example 1: Just analyze a viral trend"""
    print("=" * 70)
    print("EXAMPLE 1: Analyzing a Viral Trend")
    print("=" * 70)

    # Create analyzer
    analyzer = ViralTrendAnalyzer()

    # Analyze images (replace with your actual image paths)
    image_paths = [
        "example_images/viral_1.jpg",  # Replace with real paths
        "example_images/viral_2.jpg",
        "example_images/viral_3.jpg",
    ]

    print(f"\n📊 Analyzing {len(image_paths)} images...")
    print("Note: Replace image paths with your actual viral slideshow images\n")

    # For demo purposes, we'll show the expected workflow
    print("Expected workflow:")
    print("1. Load images from viral TikTok slideshow")
    print("2. Send to Claude Vision API for analysis")
    print("3. Extract key elements: theme, style, lighting, viral factors")
    print("4. Return structured analysis\n")

    print("Example analysis output:")
    example_analysis = {
        "theme": "Beach sunset aesthetic with friends",
        "emotional_tone": "Nostalgic, warm, carefree",
        "style": {
            "photography_type": "Candid smartphone photography",
            "lighting": "Golden hour, warm sunset glow",
            "color_palette": ["warm orange", "soft pink", "golden yellow"],
            "composition": "Casual, natural poses"
        },
        "viral_factors": [
            "Relatable summer vibes",
            "Aesthetic golden hour lighting",
            "Friend group dynamic",
            "Nostalgic feeling"
        ]
    }

    print(json.dumps(example_analysis, indent=2, ensure_ascii=False))


def example_2_generate_prompts():
    """Example 2: Generate natural prompts from analysis"""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Generating Natural Prompts")
    print("=" * 70)

    # Sample analysis (from example 1)
    analysis = {
        "theme": "Beach sunset aesthetic with friends",
        "emotional_tone": "Nostalgic, warm, carefree",
        "style": {
            "photography_type": "Candid smartphone photography",
            "lighting": "Golden hour, warm sunset glow",
            "color_palette": ["warm orange", "soft pink", "golden yellow"]
        },
        "viral_factors": [
            "Relatable summer vibes",
            "Aesthetic golden hour lighting",
            "Friend group dynamic"
        ]
    }

    print("\n🎨 Generating prompt variations...")
    print("This will create alternative concepts with the same viral potential\n")

    # Example variations
    print("Example Variation 1: Mountain Sunset with Friends")
    print("-" * 70)
    example_prompts = [
        {
            "image_number": 1,
            "main_prompt": "candid shot of friends hiking up a mountain trail at golden hour, shot on iPhone 15 Pro, warm sunset lighting, natural photography, slight motion blur, film grain",
            "style_tags": ["shot on iPhone 15 Pro", "golden hour", "natural lighting"]
        },
        {
            "image_number": 2,
            "main_prompt": "group of friends laughing at mountain summit during sunset, smartphone photography, warm orange and pink sky, authentic moment, natural colors, amateur photography",
            "style_tags": ["smartphone photography", "golden hour", "candid"]
        }
    ]

    for prompt in example_prompts:
        print(f"\nImage {prompt['image_number']}:")
        print(f"  Prompt: {prompt['main_prompt']}")
        print(f"  Tags: {', '.join(prompt['style_tags'])}")


def example_3_full_workflow():
    """Example 3: Complete workflow with mock generator"""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Full Workflow (Mock Mode)")
    print("=" * 70)

    print("\n🚀 Running complete workflow in mock mode...")
    print("(No actual API calls will be made)\n")

    # Initialize components
    prompt_gen = NaturalPromptGenerator()
    img_gen = MockHiggsFieldGenerator()

    # Sample analysis
    analysis = {
        "theme": "Urban street style aesthetic",
        "style": {
            "photography_type": "Street photography",
            "lighting": "Natural city lighting, evening"
        }
    }

    print("Step 1: Analysis")
    print(f"  Theme: {analysis['theme']}")
    print(f"  Style: {analysis['style']['photography_type']}")

    print("\nStep 2: Generating variations...")
    print("  Creating 2 different concept variations")

    # Example variations
    variations = [
        {
            "variation_id": 1,
            "concept": "Urban rooftop sunset vibes",
            "prompts": [
                {
                    "image_number": 1,
                    "main_prompt": "person standing on city rooftop at dusk, shot on iPhone, city lights background",
                    "style_tags": ["urban", "golden hour"],
                    "negative_prompt": ["3d render", "digital art"]
                }
            ]
        },
        {
            "variation_id": 2,
            "concept": "Street fashion in neon district",
            "prompts": [
                {
                    "image_number": 1,
                    "main_prompt": "candid street style photo in neon-lit district, smartphone camera, natural night photography",
                    "style_tags": ["street photography", "neon lights"],
                    "negative_prompt": ["artificial", "CGI"]
                }
            ]
        }
    ]

    print(f"  ✅ {len(variations)} variations created\n")

    print("Step 3: Generating images (mock)...")
    for var in variations:
        print(f"\n  Variation {var['variation_id']}: {var['concept']}")
        print(f"    Generating {len(var['prompts'])} images...")

        for prompt in var['prompts']:
            result = img_gen.generate_image(
                prompt=prompt['main_prompt'],
                negative_prompt=', '.join(prompt['negative_prompt'])
            )
            print(f"      Image {prompt['image_number']}: Generated (mock)")

    print("\n✅ Workflow complete!")
    print(f"📁 Images saved to: {Config.OUTPUT_DIR}/")


def example_4_prompt_optimization():
    """Example 4: Using prompt optimization utilities"""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Prompt Optimization Techniques")
    print("=" * 70)

    base_prompt = "person walking in park"

    print(f"\n📝 Base prompt: '{base_prompt}'\n")

    # Add natural imperfections
    optimized_1 = PromptOptimizer.add_natural_imperfections(base_prompt)
    print(f"1. With natural imperfections:")
    print(f"   {optimized_1}\n")

    # Add device context
    optimized_2 = PromptOptimizer.add_device_context(base_prompt)
    print(f"2. With device context:")
    print(f"   {optimized_2}\n")

    # Add lighting context
    optimized_3 = PromptOptimizer.add_lighting_context(base_prompt, "golden hour")
    print(f"3. With lighting context:")
    print(f"   {optimized_3}\n")

    # Combine all
    final_prompt = base_prompt
    final_prompt = PromptOptimizer.add_natural_imperfections(final_prompt)
    final_prompt = PromptOptimizer.add_device_context(final_prompt)
    final_prompt = PromptOptimizer.add_lighting_context(final_prompt, "golden hour")

    print(f"4. Final optimized prompt:")
    print(f"   {final_prompt}\n")

    print("✨ Notice how the prompt now sounds natural and authentic!")


def main():
    """Run all examples"""
    print("\n" + "🎬" * 35)
    print("VIRAL TIKTOK TREND GENERATOR - USAGE EXAMPLES")
    print("🎬" * 35 + "\n")

    # Run examples
    example_1_analyze_only()
    example_2_generate_prompts()
    example_3_full_workflow()
    example_4_prompt_optimization()

    print("\n" + "=" * 70)
    print("🎉 All examples completed!")
    print("=" * 70)
    print("\nNext steps:")
    print("1. Add your API keys to .env file")
    print("2. Prepare viral slideshow images")
    print("3. Run: python main.py <image_paths>")
    print("   or: streamlit run app.py")
    print("\n🚀 Start creating viral content!\n")


if __name__ == '__main__':
    main()
