import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

#Step1 : Knowlegde Base
knowledge_base = {
    "pratyush": "He is a Indian educational youtuber.",
    "age":"The age of pratyush is 25 yrs.",
    "net_worth": "He has a networth of 20000"
}
#step 2 retrival
def retrieve_info(question):
    question = question.lower()
    if "pratyush" in question:
        return knowledge_base["pratyush"]
    elif "age" in question:
        return knowledge_base["age"]
    elif "networth" in question:
        return knowledge_base["net_worth"]
    else:
        return None


def ask_llm(question):
    context = retrieve_info(question)
    sys_prompt = f"""answer in one line only. Answer only based on context. Dont hallucinate Context : {context} """
    sys_message = {
        "role": "system",
        "content": sys_prompt
    }
    message = {
        "role": "user",
        "content": question
    }
    messages = [sys_message,message]
    response = client.chat.completions.create(
        model = model,
        messages = messages,
    )
    answer = response.choices[0].message.content
    return answer

question = "Do you know padho with pratyush?"
print(ask_llm(question))