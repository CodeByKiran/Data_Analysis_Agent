from mistralai import Mistral
import os


client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


def ask_llm(prompt):

    response = client.chat.complete(
        model="mistral-large-latest",
        messages=[
            {
              "role": "user",
              "content": prompt 
            }
            ]
    )

    return response.choices[0].message.content