import os
from dotenv import load_dotenv
from mistralai import Mistral
from google import genai
from groq import Groq
from openai import OpenAI

# Load environment variables
load_dotenv()

# Initialize Clients
mistral_client = Mistral(api_key=os.getenv("MISTRAL_API_KEY"))
gemini_client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# OpenRouter uses the OpenAI SDK but points to a different base URL
openrouter_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

def ask_llm(prompt, provider="mistral"):
    """
    Routes a prompt to the specified LLM provider.
    Supported providers: 'mistral', 'gemini', 'groq', 'openrouter'
    """
    
    if provider == "mistral":
        response = mistral_client.chat.complete(
            model="mistral-large-latest",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    elif provider == "gemini":
        response = gemini_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text

    elif provider == "groq":
        response = groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    elif provider == "openrouter":
        response = openrouter_client.chat.completions.create(
            model="anthropic/claude-3.5-sonnet", # Example model
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    else:
        return "Unknown provider specified."

# Example Usage:
# print(ask_llm("Explain quantum entanglement in one sentence.", provider="groq"))