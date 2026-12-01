from pathlib import Path
import os
from groq import Groq
from dotenv import load_dotenv
from time import sleep

load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

JD = """
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

RESUME = """
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

def ask_llm(system_prompt, user_prompt):
    sys_msg = {
        "role": "system",
        "content": system_prompt
    }
    user_msg = {
        "role": "user",
        "content": user_prompt
    }
    response = client.chat.completions.create(
        model = model,
        messages = [sys_msg , user_msg]
    )
    answer = response.choices[0].message.content
    return answer

def step1_res_extract(RESUME):
    system_prompt = """
    You are a professional HR assistant.
    Extract all the skills from the user's resume.
    Do not invent any skill by yourself.
    Strictly extract the skills mentioned in the resume and return them in a comma-separated format.
    """
    user_prompt = f"""
    Extract all the skills from this resume.
    {RESUME}
    """
    return ask_llm(system_prompt, user_prompt)


def step2_jd_extract(JD):
    system_prompt = """
    You are a professional HR assistant.
    Extract all the skills from the job description(JD).
    Do not invent any skill by yourself.
    Strictly extract the skills mentioned in the JD and return them in a comma-separated format.
    """
    user_prompt = f"""
    Extract all the skills from JD.
    {JD}
    """
    return ask_llm(system_prompt, user_prompt)

def step3_compare_skills(candidate, jd):
        system_prompt = """
        You are a professional HR assistant.
        Compare the skills of the candidate and the job description and provide a score from 1 to 100.
        Also give a short verdict whether the candidate is a good fit for the role or not.
        """
        user_prompt = f"""
        Compare and match the skills.
        JD: {jd}
        Candidate: {candidate}
        """
        return ask_llm(system_prompt, user_prompt)
    
candidate = step1_res_extract(RESUME)
sleep(2)  # Adding a sleep to avoid hitting rate limits
jd = step2_jd_extract(JD)
sleep(2)  
score = step3_compare_skills(candidate, jd)
print(score)