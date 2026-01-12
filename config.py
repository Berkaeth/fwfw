"""
Configuration module for Viral TikTok Trend Generator
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Application configuration"""

    # API Keys
    ANTHROPIC_API_KEY = os.getenv('ANTHROPIC_API_KEY')
    HIGGSFIELD_API_KEY = os.getenv('HIGGSFIELD_API_KEY')

    # Model Settings
    CLAUDE_MODEL = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-5-20250929')

    # Image Generation Settings
    IMAGE_WIDTH = 1080
    IMAGE_HEIGHT = 1920  # TikTok vertical format
    NUM_VARIATIONS = 3  # Number of prompt variations to generate
    NUM_IMAGES_PER_SLIDESHOW = 7  # Standard TikTok slideshow length

    # Output Settings
    OUTPUT_DIR = 'generated_images'

    # Natural Photography Keywords (to avoid AI look)
    NATURAL_KEYWORDS = [
        "shot on iPhone 15 Pro",
        "candid photography",
        "natural lighting",
        "golden hour",
        "authentic moment",
        "smartphone photography",
        "realistic photography",
        "film grain",
        "slight motion blur",
        "real life",
        "amateur photography",
        "unedited raw photo",
        "everyday moment"
    ]

    # Anti-AI Keywords (negative prompts)
    ANTI_AI_KEYWORDS = [
        "3d render",
        "digital art",
        "artificial",
        "CGI",
        "illustration",
        "painting",
        "cartoon",
        "anime",
        "synthetic",
        "perfect lighting",
        "studio lighting",
        "photoshop",
        "overly saturated",
        "unrealistic",
        "fantasy"
    ]

    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY is required in .env file")
        if not cls.HIGGSFIELD_API_KEY:
            raise ValueError("HIGGSFIELD_API_KEY is required in .env file")

        # Create output directory
        os.makedirs(cls.OUTPUT_DIR, exist_ok=True)
