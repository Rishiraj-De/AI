import os 
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel
import json
import pymupdf


load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API_ERROR")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

doc = pymupdf.open("dummy_backend_developer_resume.pdf")
resume_text = ""
for page in doc:
    resume_text+=page.get_text()

class Details(BaseModel):
    exp:int
    skills:list[str]
    matching_percent:float

schema = Details.model_json_schema()
hr_list = {
    "exp":2,
    "skills":["java","machine learning", "pydantic"]
}

system_prompt = f"""
Extract the information strictly on the based schema and give the json format output.
{schema}
"""

role = "user"
content = f"""
This is a resume . Please extract the personal information
from this. {resume_text} and match the content with {hr_list}
and tell the matching percentage
"""

message = {
    "role":role,
    "content":content
}

system_message = {
    "role":"system",
    "content":system_prompt
}

response_format = {
    "type":"json_object"
}

messages = [system_message,message]
response = client.chat.completions.create(model = model, messages = messages , response_format = response_format)



answer = response.choices[0].message.content



raw_json = answer
datafile = json.loads(raw_json)
details = Details(**datafile)

print(details.matching_percent)
