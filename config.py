"""
Viral TikTok Trend Generator - Configuration
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# Model Settings
MODEL_NAME = "claude-sonnet-4-5-20250929"

# Slideshow Settings
DEFAULT_SLIDESHOW_COUNT = 7
MIN_SLIDESHOW_COUNT = 3
MAX_SLIDESHOW_COUNT = 12

# Prompt Engineering Settings
PHOTOGRAPHY_STYLES = [
    "professional iPhone photography",
    "candid smartphone shot",
    "natural daylight photography",
    "golden hour photography",
    "lifestyle photography",
    "street photography style",
    "documentary style photo",
    "spontaneous moment capture"
]

LIGHTING_CONDITIONS = [
    "natural window light",
    "golden hour sunlight",
    "soft overcast lighting",
    "warm indoor lighting",
    "bright daylight",
    "sunset lighting",
    "morning light",
    "soft shadows"
]

CAMERA_QUALITIES = [
    "shot on iPhone 15 Pro",
    "smartphone photography",
    "high quality mobile camera",
    "modern phone camera",
    "professional mobile photography"
]

# Realistic Photo Attributes
NATURAL_ELEMENTS = [
    "slightly grainy",
    "authentic colors",
    "natural skin tones",
    "real world environment",
    "genuine moment",
    "unposed",
    "casual atmosphere",
    "everyday setting"
]

# Trend Variation Strategies
VARIATION_STRATEGIES = [
    "different_location",      # Farklı mekan
    "different_style",         # Farklı stil
    "different_mood",          # Farklı mood
    "different_subject",       # Farklı konu
    "different_color_palette", # Farklı renk paleti
    "different_time_of_day",   # Farklı zaman
    "similar_vibe"             # Benzer vibe ama farklı execution
]
