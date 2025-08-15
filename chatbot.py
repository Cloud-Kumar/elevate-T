# broadened_chatbot.py
import random
import datetime
import re

def show_menu(user_name):
    """Displays the chatbot's capabilities."""
    print("-" * 25)
    print(f"What would you like to do, {user_name}?")
    print("- Ask 'how are you?'")
    print("- Ask for the 'time' or 'date'")
    print("- Ask for the 'weather'")
    print("- Ask for a 'joke' or a 'fact'")
    print("- Ask me to 'calculate 10 + 5'")
    print("- Ask me to 'recommend a movie'")
    print("- Tell me to 'remember that I like...'")
    print("- Ask 'what do you remember about me?'")
    print("- Type 'bye' to exit.")
    print("-" * 25)

def chatbot():
    """
    A broad, interactive chatbot that remembers user details, gives recommendations,
    and has a more structured, expandable design.
    """
    # --- Data for the chatbot ---
    user_name = ""
    memory = {}

    # --- Data Lists ---
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "What do you call fake spaghetti? An Impasta!",
        "Why did the bicycle fall over? Because it was two tired!"
    ]
    fun_facts = [
        "The national animal of Scotland is the unicorn.",
        "A group of flamingos is called a 'flamboyance'.",
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are over 3,000 years old and still perfectly edible.",
        "Octopuses have three hearts."
    ]
    movie_recommendations = {
        "sci-fi": ["Blade Runner", "The Matrix", "Interstellar"],
        "comedy": ["Superbad", "Booksmart", "The Grand Budapest Hotel"],
        "action": ["Mad Max: Fury Road", "John Wick", "Die Hard"],
        "drama": ["The Shawshank Redemption", "Forrest Gump", "Parasite"]
    }
    goodbyes = ["Goodbye, {name}! It was nice chatting.", "Talk to you later, {name}!", "Bye, {name}! Have a great day."]

    # --- Introduction ---
    print("🤖 Hello! I'm a much broader chatbot now. Let's chat!")
    
    # --- Get User's Name ---
    while not user_name:
        user_name = input("Chatbot: First, what should I call you?\nYou: ").strip().title()
        if not user_name:
            print("Chatbot: Please tell me your name.")

    print(f"Chatbot: It's great to meet you, {user_name}!")
    show_menu(user_name)

    # --- Main Chat Loop ---
    while True:
        user_input = input(f"{user_name}: ").lower()

        # --- Keyword-based response logic ---

        if any(word in user_input for word in ["hello", "hi", "hey"]):
            print(f"Chatbot: Hello again, {user_name}!")
        
        elif "how are you" in user_input:
            print("Chatbot: I'm doing wonderfully, thanks for asking! I'm ready to help.")

        elif "joke" in user_input:
            print(f"Chatbot: Here's one for you: {random.choice(jokes)}")
        
        elif "fact" in user_input:
            print(f"Chatbot: Here's a fun fact: {random.choice(fun_facts)}")

        elif "time" in user_input:
            now = datetime.datetime.now()
            print(f"Chatbot: The current time is {now.strftime('%I:%M %p')}.")

        elif "date" in user_input:
            today = datetime.date.today()
            print(f"Chatbot: Today's date is {today.strftime('%B %d, %Y')}.")

        elif "weather" in user_input:
            location = input("Chatbot: Where are you located?\nYou: ").title()
            print(f"Chatbot: I can't check the real weather, but I bet it's lovely in {location}!")
        
        elif "calculate" in user_input:
            match = re.search(r'(\d+)\s*([+\-*/])\s*(\d+)', user_input)
            if match:
                num1, operator, num2 = int(match.group(1)), match.group(2), int(match.group(3))
                if operator == '+': result = num1 + num2
                elif operator == '-': result = num1 - num2
                elif operator == '*': result = num1 * num2
                elif operator == '/' and num2 != 0: result = num1 / num2
                else: result = "an error (division by zero)."
                print(f"Chatbot: The result is {result}.")
            else:
                print("Chatbot: Please format your request like 'calculate 5 + 3'.")

        elif "recommend" in user_input:
            genre = input("Chatbot: What genre of movie do you like? (e.g., sci-fi, comedy)\nYou: ").lower()
            if genre in movie_recommendations:
                print(f"Chatbot: For {genre}, I'd recommend '{random.choice(movie_recommendations[genre])}'.")
            else:
                print("Chatbot: I don't have recommendations for that genre, sorry!")

        elif "remember that" in user_input:
            fact_to_remember = user_input.split("remember that", 1)[1].strip()
            memory['user_fact'] = fact_to_remember
            print(f"Chatbot: Got it! I'll remember that you said '{fact_to_remember}'.")
        
        elif "what do you remember" in user_input:
            if 'user_fact' in memory:
                print(f"Chatbot: I remember you told me that '{memory['user_fact']}'.")
            else:
                print("Chatbot: You haven't told me anything to remember yet!")

        elif any(word in user_input for word in ["thank", "thanks"]):
            print(f"Chatbot: You're welcome, {user_name}!")
        
        elif "help" in user_input or "menu" in user_input:
            show_menu(user_name)

        elif any(word in user_input for word in ["bye", "exit", "quit"]):
            print(f"Chatbot: {random.choice(goodbyes).format(name=user_name)}")
            break

        else:
            print("Chatbot: I'm not sure how to respond to that. Type 'help' to see what I can do.")

if __name__ == "__main__":
    chatbot()
