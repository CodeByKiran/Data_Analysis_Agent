import os
from dotenv import load_dotenv
from google import genai
from mistralai import Mistral
from openai import OpenAI

# -------------------------
# Load Environment Variables
# -------------------------

load_dotenv()

# -------------------------
# Choose LLM Provider
# -------------------------

PROVIDER = input(
    "Choose LLM Provider (groq / openrouter / mistral / gemini): "
).lower()

# -------------------------
# Initialize Clients
# -------------------------

mistral_client = Mistral(
    api_key=os.getenv("MISTRAL_API_KEY")
)

groq_client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

openrouter_client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# -------------------------
# LLM Function
# -------------------------

def ask_llm(prompt: str):

    # -------------------------
    # Mistral
    # -------------------------
    if PROVIDER == "mistral":

        response = mistral_client.chat.complete(
            model="mistral-large-latest",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    # -------------------------
    # Groq
    # -------------------------
    elif PROVIDER == "groq":

        response = groq_client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    # -------------------------
    # OpenRouter
    # -------------------------
    elif PROVIDER == "openrouter":

        response = openrouter_client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        return response.choices[0].message.content

    # -------------------------
    # Gemini
    # -------------------------
    elif PROVIDER == "gemini":

        response = gemini_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[prompt]
        )

        # Gemini response handling
        if hasattr(response, "text") and response.text:
            return response.text
        else:
            return response.candidates[0].content.parts[0].text

    # -------------------------
    # Invalid Provider
    # -------------------------
    else:

        return "Invalid provider selected."