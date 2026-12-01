import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import json


load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("API_ERROR")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"


##STRUCTURED OUTPUT 
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema = Ticket.model_json_schema()

response_format = {
    "type":"json_object"
}

system_prompt = f"""
Extract the information strictly on the based schema and give the json format output.
{schema}
"""


text = "Hello my name is Rishi . I bought an Iphone and it stopped working . My address is Delhi . contact me on abc@gmail.com and 889992992"


role = "user"
content = f"""
This is a customer ticket . Please extract the personal information
from this. {text}
"""


message = {
    "role":role,
    "content":content
}

system_message = {
    "role":"system",
    "content":system_prompt
}

messages = [system_message,message]
response = client.chat.completions.create(model = model, messages = messages , response_format = response_format)



answer = response.choices[0].message.content
print(answer)


## how to read json object 
raw_json = answer
data_file = json.loads(raw_json)
ticket = Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)