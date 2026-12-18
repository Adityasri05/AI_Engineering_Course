
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key not found!")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role = "user"
prompt = "Suggest a name for my food company."

message_system = {
    "role": "system",
    "content": "You are  brand manager who suggess name for my food company. Name should be in one word also there should be one answer."
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=1
)

# print(response)

print("##################")

answer = response.choices[0].message.content
print(answer)

# print(response.choices[0].message.content)
