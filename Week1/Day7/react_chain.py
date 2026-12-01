import os
from time import sleep
from dotenv import load_dotenv
from groq import Groq
import re

# Load environment variables
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"


# -----------------------------
# TOOLS
# -----------------------------

def get_product_price(product):
    if product == "iphone18":
        return 165000
    elif product == "iphone17":
        return 120000
    else:
        return "Product not found"


def calculator(expression):
    try:
        return eval(expression)
    except Exception as e:
        return f"Error in calculation: {e}"


tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}


# -----------------------------
# SYSTEM PROMPT
# -----------------------------

system_prompt = """
You are a shopping assistant.

You have these tools available to you:
get_product_price(product)
calculator(expression)

IMPORTANT:
Call tools exactly like these examples:
Action: get_product_price("iphone18")
Action: calculator("5000-1000")

Never write:
get_product_price(product = "iphone18")
or
calculator(expression = "5000-1000")

Follow these rules:
1. Decide what you need to do next.
2. Call only one tool at a time.
3. After writing an action STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an observation.
6. Then decide what to do next based on the observation.
7. When task is complete, write a final answer.
8. For questions about product prices, you MUST call get_product_price first.
9. If the user asks how much money will remain,
you MUST call calculator after obtaining the price.
10. Never provide a final answer before using the required tools.
11. If a tool can answer a question, you are not allowed
    to answer from your own knowledge.

Example:

User: I have 200000 rupees. I want to buy iphone18.

Thought: I need to retrieve the product price first.
Action: get_product_price("iphone18")

After receiving Observation: 165000

Thought: Now I need to calculate the remaining balance.
Action: calculator("200000-165000")

After receiving Observation: 35000

Final Answer: You will have 35000 rupees remaining.

FORMAT:

Thought: what you need to do
Action: tool_name(argument)

When finished:
Final Answer: your answer
"""


# -----------------------------
# AGENT
# -----------------------------

def run_agent(question):

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    # Track tools used by the agent
    used_tools = set()

    # Required tools for this shopping calculation
    required_tools = {"get_product_price", "calculator"}

    for step in range(5):

        print("\n--------------------------------")
        print("STEP", step + 1)
        print("--------------------------------")

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0
        )

        answer = response.choices[0].message.content

        print(answer)

        # -----------------------------
        # CHECK FINAL ANSWER
        # -----------------------------

        if "Final Answer" in answer:

            # Check whether all required tools were used
            if required_tools.issubset(used_tools):

                print("\nAgent has finished.")
                break

            else:

                print("\nAgent tried to finish without using all required tools.")

                # Add the incorrect response to memory
                messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # Tell the LLM to continue using tools
                messages.append({
                    "role": "user",
                    "content": (
                        "You have not used all required tools yet. "
                        "You MUST call get_product_price first, then calculator. "
                        "Do not provide a final answer yet."
                    )
                })

                continue


        # -----------------------------
        # EXTRACT ACTION
        # -----------------------------

        match = re.search(r"Action:\s*(\w+)\((.*)\)", answer)

        if match:

            tool_name = match.group(1)

            tool_input = match.group(2).strip()

            # Remove quotation marks around the input
            tool_input = tool_input.strip('"').strip("'")

            # -----------------------------
            # EXECUTE TOOL
            # -----------------------------

            if tool_name in tools:

                tool = tools[tool_name]

                observation = tool(tool_input)

                # Track tool usage
                used_tools.add(tool_name)

            else:

                observation = f"Tool {tool_name} not found."


            print("Observation:", observation)


            # -----------------------------
            # ADD AGENT RESPONSE TO MEMORY
            # -----------------------------

            messages.append({
                "role": "assistant",
                "content": answer
            })


            # -----------------------------
            # SEND OBSERVATION TO LLM
            # -----------------------------

            messages.append({
                "role": "user",
                "content": "Observation: " + str(observation)
            })

            sleep(2)


        else:

            print("No valid action found.")
            break


# -----------------------------
# USER QUESTION
# -----------------------------

prompt = """
I have 200000 rupees. I want to buy an iphone18.
How much money will I have left after buying it?
"""

run_agent(prompt)