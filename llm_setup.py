"""
LLM initialization and setup for Groq API
"""

from langchain_groq import ChatGroq
import config


class GroqLLM:
    """
    Wrapper class for Groq LLM with easy configuration
    """

    def __init__(self):
        """Initialize with default settings"""
        self.default_model = config.DEFAULT_MODEL
        self.default_temperature = config.DEFAULT_TEMPERATURE
        self.default_max_tokens = config.DEFAULT_MAX_TOKENS

    def create_llm(self, model_id=None, temperature=None, max_tokens=None):
        """
        Create a Groq LLM instance with specified parameters
        """
        # Use defaults if not specified
        model_id = model_id or self.default_model
        temperature = temperature if temperature is not None else self.default_temperature
        max_tokens = max_tokens if max_tokens is not None else self.default_max_tokens

        # Validate model safely
        if model_id not in config.GROQ_MODELS:
            print(f"⚠️ Model '{model_id}' not found. Falling back to default model.")
            model_id = self.default_model

        # ✅ Clean & supported initialization
        llm = ChatGroq(
            groq_api_key=config.GROQ_API_KEY,
            model=model_id,
            temperature=temperature,
            max_tokens=max_tokens,
            timeout=30,
            max_retries=2
        )

        print(f"🤖 Created LLM: {config.GROQ_MODELS[model_id]['name']}")
        print(f"   Temperature: {temperature}, Max Tokens: {max_tokens}")

        return llm

    def get_model_info(self, model_id=None):
        """Get information about a model"""
        model_id = model_id or self.default_model
        return config.GROQ_MODELS.get(model_id, {})

    def list_models(self):
        """List all available models"""
        return config.GROQ_MODELS


# ✅ Safe lazy-loading (no crash on import)
groq_llm = GroqLLM()


def get_llm(model_id=None, temperature=None, max_tokens=None):
    """Quick function to get an LLM instance"""
    return groq_llm.create_llm(model_id, temperature, max_tokens)


def test_llm():
    """Test the LLM setup with a simple prompt"""
    print("\n🧪 Testing LLM setup...")

    try:
        test_prompt = "Explain artificial intelligence in one sentence."
        llm = get_llm()
        response = llm.invoke(test_prompt)

        # ✅ Handle old & new response formats safely
        output = response.content if hasattr(response, "content") else str(response)

        print("✅ LLM test successful!")
        print(f"📝 Prompt: {test_prompt}")
        print(f"🤖 Response: {output}")

        return True

    except Exception as e:
        print(f"❌ LLM test failed: {e}")
        return False


if __name__ == "__main__":
    test_llm()
