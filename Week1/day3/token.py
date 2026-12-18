
import os
from dotenv import load_dotenv
from typer import prompt
from groq import Groq

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API Key not found!")

client = Groq(api_key=my_api_key)

model = "openai/gpt-oss-120b"

role = "user"

# Prompts
prompt1 = "Hi"
prompt2 = "Explain time travel in Detail"
prompt3 = "Write a 1000 word essay on Machine Learning"

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:
    message={
        "role": role,
        "content": prompt
    }

messages = [message]

response = client.chat.completions.create(model=model, messages=messages, max_tokens=50)

usage = response.usage
print(f"Prompt: {prompt} --> your tokens: {usage.prompt_tokens}, completion tokens: {usage.completion_tokens}, total tokens: {usage.total_tokens}")




# message = {
#     "role": role,
#     "content": prompt
# }

# messages = [message_system, message]

# response = client.chat.completions.create(
#     model=model,
#     messages=messages,
#     temperature=1
# )

# print(response)

# print("##################")

# answer = response.choices[0].message.content
# print(answer)

# print(response.choices[0].message.content)
