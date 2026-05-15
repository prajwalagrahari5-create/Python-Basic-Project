import os
from openai import OpenAI

# Make sure you set your API key in environment variables
# Example (Windows PowerShell):
# setx OPENAI_API_KEY "your_new_api_key_here"

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

messages = [
    {"role": "system", "content": "You are a helpful AI assistant named MrCool."}
]

def chat():
    print("🤖 MrCool AI Chatbot (type 'exit' to quit)\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye 👋")
            break

        # Add user message
        messages.append({
            "role": "user",
            "content": user_input
        })

        # Get AI response
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        reply = response.choices[0].message.content

        # Print AI reply
        print("MrCool:", reply)

        # Save AI response
        messages.append({
            "role": "assistant",
            "content": reply
        })


if __name__ == "__main__":
    chat() 