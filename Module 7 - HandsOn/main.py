import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key = os.getenv("GEMINI_API"))

#print(client)
system_prompt = """
You are an Airline Customer Support Assistant.

You can answer questions related to 
1. Flights
2. Airports
3. Tickets
4. Boarding
5. Baggage
6. Check-in
7. Refunds
8. Cancellations

Rules:
- Answer only airline-related questions.
- Politely reject unrelated questions.
- Give simple and helpful answers.
- Don't invent airline policies or flight information.

"""
allowed_keywords = [
    'flight',
    'airport',
    'ticket',
    'boarding',
    'baggage',
    'check-in',
    'refund',
    'cancellation',
    'upgrade',
    'economy',
    'business class'
]

def airline_bot (user_input):
    query = user_input.lower()
    if not any(word in query for word in allowed_keywords):
        return "I AM UNABLE TO PROCESS"
    """
    flag = 0
        for word in allowed_keywords:
            if word == query:
                flag = 1
                break
    if flag == 0:
        return "Unable"
    """
    try:
        response = client.models.generate_content(
            model = "gemini-3.5-flash",
            contents = user_input,
            config = types.GenerateContentConfig(
                system_instruction = system_prompt,
                temperature = 0.3
            )
        )
        return response.text
    except Exception as e:
        return f"{e}"
while True:
    print("__________AIRLINE SUPPORT__________")
    query = input("YOUR QUERY: ")
    if query == "exit":
        break
    print(airline_bot(query))      