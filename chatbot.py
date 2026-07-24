# ============================================
# CUSTOMER SUPPORT CHATBOT
# ============================================
# This script creates a friendly chatbot that answers
# customer questions using our business FAQ and OpenRouter AI.
#
# How it works:
# 1. Reads the FAQ file to understand our business
# 2. Connects to OpenRouter API (OpenAI-compatible) for smart responses
# 3. Runs in a loop - user asks questions, bot responds
# 4. Type 'exit' to quit
# ============================================

# ---- IMPORT LIBRARIES ----
# os: helps us work with files and environment variables
# dotenv: loads secret settings from .env file
# openai: connects to OpenRouter's OpenAI-compatible API
import os
from dotenv import load_dotenv
from openai import OpenAI

# ---- STEP 1: LOAD SECRET API KEY ----
# Load variables from .env file (like our secret API key)
load_dotenv()

# Get the API key from environment variables
# This keeps our key safe and out of the main code
api_key = os.getenv("OPENROUTER_API_KEY")

# Check if API key exists - give a helpful error if missing
if not api_key:
    print("ERROR: No API key found!")
    print("Please create a .env file with your OPENROUTER_API_KEY.")
    print("See .env.example for help.")
    exit()

# ---- STEP 2: CONNECT TO OPENROUTER API ----
# Configure the OpenRouter client with our key
print("Connecting to OpenRouter AI...")
try:
    # Create a client to talk to OpenRouter using the OpenAI-compatible API
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    print("Connected successfully!")
    print()
except Exception as e:
    # Show the full error if we can't connect
    print(f"ERROR: Could not connect to OpenRouter API: {e}")
    print("Check your API key and internet connection.")
    exit()

# ---- STEP 3: LOAD FAQ CONTENT ----
# This reads our business FAQ so the AI knows our policies
print("Loading FAQ...")

# Try to open and read the FAQ file
try:
    with open('faq.txt', 'r', encoding='utf-8') as file:
        # Read the entire FAQ and store it
        faq_content = file.read()
    print("FAQ loaded successfully!")
    print()
except FileNotFoundError:
    # If the file doesn't exist, tell the user and stop
    print("ERROR: faq.txt file not found!")
    print("Make sure faq.txt is in the same folder as this script.")
    exit()

# ---- STEP 4: CREATE A FRIENDLY SYSTEM PROMPT ----
# This tells the AI how to behave - like a helpful business owner
# It instructs the AI to use ONLY our FAQ for accurate answers
system_instruction = """You are a friendly and helpful customer support assistant for our small business.

YOUR PERSONALITY:
- Warm, welcoming, and professional
- Enthusiastic about helping customers
- Uses emojis occasionally to be friendly (like 😊, ☕, 🍰)
- Keeps responses clear and easy to understand

YOUR RULES:
1. ONLY answer questions based on the FAQ content provided below
2. If the question is NOT in the FAQ, politely say you don't have that information
3. Never make up information or guess
4. Always be helpful and suggest asking staff for more details if needed
5. Use the FAQ as your single source of truth

BUSINESS FAQ (Use this to answer all questions):
""" + faq_content

# ---- STEP 5: START THE CHATBOT LOOP ----
# This runs forever until the user types 'exit'
print("=" * 50)
print("  WELCOME TO OUR CUSTOMER SUPPORT CHATBOT!  ")
print("=" * 50)
print("I'm here to help with questions about our business.")
print("Type 'exit' or 'quit' anytime to leave.")
print("-" * 50)
print()

# Start an infinite loop (keeps running until we break out)
while True:
    # Get input from the user (what they type in the terminal)
    user_input = input("You: ").strip()

    # ---- CHECK IF USER WANTS TO EXIT ----
    # If they type 'exit' (case-insensitive), break the loop
    if user_input.lower() in ['exit', 'quit']:
        print()
        print("Bot: Thank you for chatting! Have a wonderful day! 😊")
        print("Goodbye!")
        break

    # Skip empty messages (don't send blank text to AI)
    if not user_input:
        print("Bot: I didn't catch that. Could you ask me something? 😊")
        continue

    # ---- SEND QUESTION TO OPENROUTER AI ----
    print("Bot: Let me check that for you...")
    print()

    try:
        # Send the user's question along with our system instructions
        # The AI will use the FAQ to give an accurate answer
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[
                {"role": "system", "content": system_instruction},
                {"role": "user", "content": user_input}
            ]
        )

        # Get the AI's response text and print it nicely
        content = response.choices[0].message.content
        bot_response = content.strip() if content else "I couldn't generate a response. Please try again."
        print(f"Bot: {bot_response}")

    except Exception as e:
        # Show the full error message so we can debug issues
        print(f"Bot: Sorry, something went wrong. Error: {e}")
        print("Please try again in a moment, or ask our staff directly.")

    # Add a blank line for nice spacing between messages
    print()