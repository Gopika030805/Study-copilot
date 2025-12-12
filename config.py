"""
Configuration settings for Study Copilot with Groq
"""

import os
from dotenv import load_dotenv

# =====================================================
# ENVIRONMENT LOADING
# =====================================================

def is_docker():
    """Detect if running inside a Docker container"""
    path = "/proc/self/cgroup"
    return (
        os.path.exists("/.dockerenv")
        or (os.path.isfile(path) and any("docker" in line for line in open(path)))
    )


IS_DOCKER = is_docker()

# Load .env ONLY when running locally
if not IS_DOCKER:
    load_dotenv()


# =====================================================
# GROQ API CONFIGURATION
# =====================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Updated Groq Model List
GROQ_MODELS = {
    "llama-3.1-8b-instant": {
        "name": "Llama 3.1 8B Instant",
        "description": "Fast, efficient model for study usage",
        "context_window": 8192,
        "speed": "Very Fast",
        "best_for": "General explanations, study plans",
    },
    "llama-3.1-70b-versatile": {
        "name": "Llama 3.1 70B Versatile",
        "description": "Powerful model with high reasoning ability",
        "context_window": 8192,
        "speed": "Fast",
        "best_for": "Complex topics and deep explanations",
    },
    "mixtral-8x7b-32768": {
        "name": "Mixtral 8x7B",
        "description": "Mixture of experts; great for reasoning",
        "context_window": 32768,
        "speed": "Medium",
        "best_for": "Practice questions, reasoning tasks",
    },
    "gemma2-9b-it": {
        "name": "Gemma2 9B",
        "description": "Lightweight and fast model for simple learning tasks",
        "context_window": 8192,
        "speed": "Very Fast",
        "best_for": "Summaries, simple explanations",
    },
}

# Default model and generation settings
DEFAULT_MODEL = "llama-3.1-8b-instant"
DEFAULT_TEMPERATURE = 0.4
DEFAULT_MAX_TOKENS = 2048


# =====================================================
# CONFIG VALIDATION
# =====================================================

def validate_config():
    """Validate configuration and show helpful messages"""

    # 1. Validate API Key
    if not GROQ_API_KEY:
        if IS_DOCKER:
            raise ValueError(
                "❌ No GROQ_API_KEY found.\n"
                "➡ Set it when running Docker:\n"
                "   docker run -e GROQ_API_KEY=your_key image_name\n\n"
                "Or in docker-compose:\n"
                "   environment:\n"
                "     - GROQ_API_KEY=your_key"
            )
        else:
            raise ValueError(
                "❌ GROQ_API_KEY not found.\n"
                "Please add it to your local .env file as:\n"
                "GROQ_API_KEY=your_key_here\n"
            )

    # 2. Warn if API key looks incorrect
    if not GROQ_API_KEY.startswith("gsk_"):
        print("⚠️ Warning: Groq API keys normally start with 'gsk_'")

    # 3. Validate default model
    if DEFAULT_MODEL not in GROQ_MODELS:
        raise ValueError(
            f"❌ DEFAULT_MODEL '{DEFAULT_MODEL}' is not listed in GROQ_MODELS."
        )

    # Success message
    print("✅ Configuration loaded successfully!")
    print(f"📌 Running inside Docker: {IS_DOCKER}")
    print(f"🤖 Default model: {GROQ_MODELS[DEFAULT_MODEL]['name']}")
    print(f"📊 Total available models: {len(GROQ_MODELS)}")

    return True


# Run validation automatically
if __name__ != "__main__":
    validate_config()
