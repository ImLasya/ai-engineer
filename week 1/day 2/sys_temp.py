import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing.")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"

prompt = "Write a short poem about the beauty of nature."

message_system = {
    "role": "system",
    "content": "You are a helpful assistant that writes creative and engaging content."
}

response = client.chat.completions.create(
    model=model,
    messages=[
        message_system,
        {"role": "user", "content": prompt}
    ],
    temperature=1,
)

print(response.choices[0].message.content)