from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Your API key (replace with yours)
API_KEY = os.getenv("API_KEY")  # 🔴 REPLACE THIS WITH YOUR KEY

# Initialize client
client = OpenAI(api_key=API_KEY)

def chat():
    print("🤖 AI Chatbot Started! (Type 'exit' to quit)")
    print("-" * 40)
    
    messages = [
        {"role": "system", "content": "You are a helpful AI assistant. Be concise but thorough."}
    ]
    
    while True:
        # Get user input
        user_input = input("👤 You: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'bye']:
            print("🤖 AI: Goodbye! Have a great day!")
            break
        
        # Add user message
        messages.append({"role": "user", "content": user_input})
        
        try:
            # Call OpenAI API
            response = client.chat.completions.create(
                model="gpt-4o-mini",  # Fast, cheap model
                messages=messages,
                max_tokens=500
            )
            
            # Get AI response
            ai_message = response.choices[0].message.content
            
            # Print response
            print(f"🤖 AI: {ai_message}")
            print("-" * 40)
            
            # Add AI message to history
            messages.append({"role": "assistant", "content": ai_message})
            
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    chat()