import os 
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API_ERROR")

client = Groq(api_key = my_api_key)
model = "openai/gpt-oss-120b"

def llm_ans(prompt):
    message={
        "role":"user",
        "content":prompt
    }
    messages = [message]
    response = client.chat.completions.create(model = model ,messages = messages)
    ans = response.choices[0].message.content
    return ans

bad_prompt = """
This is a user complaint.
My laptop is not working properly.
Classify this .
"""

good_prompt = """
#ROLE:
You are a customer support agent at a mobile/laptop company.
#TASK:
You have to classify the user complaint into a category.
#CONSTRAINTS:
You should only classify the complaint into one of the following categories: 
Billing,Technical,Return.
#OUTPUT FORMAT:
One Word answer from the following categories: Billing,Technical,Return.
#Example:
User Complaint: My laptop is not working properly Then is Technical.
#FALLBACK:
If the complaint does not fit into any of the above categories, respond with "Other".
#user Complaint:
My laptop is not working properly.
"""


print(llm_ans(good_prompt))