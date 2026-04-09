## Build an Application that will take user input, pass it through the OpenAI model, and return the response


# Load the env variables from .env file
from dotenv import load_dotenv
load_dotenv()

import os

# api_key = os.getenv("OPENAI_API_KEY")

# os.environ["OPENAI_API_KEY"] = "WRONG-KEY"

# Take use input

user_input = input("Please enter your question: ")

# Make an LLM call to OpenAI
from openai import OpenAI

client = OpenAI()

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": user_input},
    ],
    # api_key=api_key
)


print(response.choices[0].message.content)
