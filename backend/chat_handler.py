from groq import Groq
from backend.config import GROQ_API_KEY
from backend.image_handler import encode_image

client = Groq(api_key=GROQ_API_KEY)
MODEL = "meta-llama/llama-4-maverick-17b-128e-instruct"

def chat_with_ai(query_text, image_path=None):
    messages = [
        {
            "role": "user",
            "content": [{"type": "text", "text": query_text}]
        }
    ]
    
    if image_path:
        messages[0]["content"].append({
            "type": "image_url",
            "image_url": {"url": encode_image(image_path)}
        })
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )
    return response.choices[0].message.content
