import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API_ERROR")

##CLIENT CREATION
client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"
role = "user"
content = "Suggest a name for my food company in one word"

##SYSTEM
message_system = {
    "role":"system",
    "content":"you are a brand manager who suggest name for my food company"
}

message = {
    "role":role,
    "content":content
}
messages = [message_system,message]

##TEMPERATURE
response = client.chat.completions.create(model = model, messages = messages , temperature = 2)
#print(response)


answer = response.choices[0].message.content
print(answer)