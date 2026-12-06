import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing.")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-20b"
# //3 prompts
prompt1="Hi"
prompt2="Explain time travel in 2 lines."
prompt3="Write a 1000 word essay on the history of AI."

# prompt = "Write a short poem about the beauty of nature."
prompts=[prompt1,prompt2,prompt3]
for prompt in prompts:
    message={
        "role": "user",
        "content": prompt
    }
    response = client.chat.completions.create(
        model=model,
        messages=[message],
    )
    usage = response.usage
    print(f"Prompt: {prompt}")
    print(f"Tokens used: {usage.total_tokens}")
    print(f"Prompt tokens: {usage.prompt_tokens}")
    print(f"Completion tokens: {usage.completion_tokens}")
    print(f"Response: {response.choices[0].message.content}")

    # print(response.choices[0].message.content)