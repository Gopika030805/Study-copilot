"""
Test configuration setup
"""
import config

print("=" * 50)
print("Testing Study Copilot Configuration")
print("=" * 50)

print(f"\n📦 API Key loaded: {'✅ Yes' if config.GROQ_API_KEY else '❌ No'}")
if config.GROQ_API_KEY:
    print(f"   Key ends with: ...{config.GROQ_API_KEY[-8:]}")
    
print(f"\n🤖 Available Models:")
for model_id, model_info in config.GROQ_MODELS.items():
    print(f"   • {model_info['name']} ({model_id})")
    print(f"     Speed: {model_info['speed']} | Best for: {model_info['best_for']}")

print(f"\n⚙️ Default Settings:")
print(f"   Model: {config.GROQ_MODELS[config.DEFAULT_MODEL]['name']}")
print(f"   Temperature: {config.DEFAULT_TEMPERATURE}")
print(f"   Max Tokens: {config.DEFAULT_MAX_TOKENS}")

print("\n" + "=" * 50)
print("Configuration test complete! ✅")
print("=" * 50)