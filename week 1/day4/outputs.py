import os
import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

model = "openai/gpt-oss-20b"

class Ticket(BaseModel):
    name: str
    email: str
    category: str

schema = Ticket.model_json_schema()

response_format = {
    "type": "json_object"
}

message_system = {
    "role": "system",
    "content": f"""
    You are a customer support ticket extraction assistant.

    Extract the name, email and issue category
    from the user's message.

    Return only valid JSON following this schema:

    {json.dumps(schema)}
    """
}

message_user = {
    "role": "user",
    "content": """
    Hi, my name is Priya.
    My email is priya@example.com.
    I am unable to log in to my account.
    """
}

response = client.chat.completions.create(
    model=model,
    messages=[message_system, message_user],
    response_format=response_format
)

result = response.choices[0].message.content

print("Raw JSON response:")
print(result)

# Validate JSON using Pydantic
ticket = Ticket.model_validate_json(result)

print("Validated response:")
print(ticket)

print("Name:", ticket.name)
print("Email:", ticket.email)
print("Category:", ticket.category)