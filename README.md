# Broadened Chatbot

This is a simple, yet interactive command-line chatbot written in Python. It's designed to be more engaging than a basic response bot, with features like memory, calculations, and recommendations, all running within a terminal window.

---

## Features

This chatbot comes with a variety of interactive features:

* **Personalized Greetings**: Asks for the user's name and uses it throughout the conversation for a personal touch.
* **Tells Jokes & Fun Facts**: Can share a random joke or a fun fact from its predefined lists to keep the conversation light and interesting.
* **Date & Time**: Quickly provides the current system date and time.
* **Basic Calculator**: Performs simple arithmetic operations (+, -, \*, /) using regular expressions to parse the user's input (e.g., `calculate 10 + 5`).
* **Movie Recommendations**: Suggests movies from different genres like sci-fi, comedy, action, and drama.
* **Memory Function**: Can remember a specific piece of information the user provides using the `remember that...` command and recall it later.
* **Interactive Menu**: A `help` or `menu` command displays all available actions, making it easy for the user to know what they can do.
* **Graceful Exit**: Responds with a randomized, friendly goodbye message when the user decides to end the chat.

---

## How to Run

No external libraries are needed to run this script. All required modules (`random`, `datetime`, `re`) are part of the Python Standard Library.

### Prerequisites

* **Python 3** installed on your system.

### Steps

1.  Save the code as `broadened_chatbot.py`.
2.  Open your terminal or command prompt.
3.  Navigate to the directory where you saved the file.
4.  Run the script using the following command:
    ```bash
    python broadened_chatbot.py
    ```
5.  Follow the on-screen prompts to start chatting!

---

## Example Interaction

Here is a quick example of what a conversation with the chatbot might look like:

```text
🤖 Hello! I'm a much broader chatbot now. Let's chat!
Chatbot: First, what should I call you?
You: Alex
Chatbot: It's great to meet you, Alex!
-------------------------
What would you like to do, Alex?
- Ask 'how are you?'
- Ask for the 'time' or 'date'
- Ask for the 'weather'
- Ask for a 'joke' or a 'fact'
- Ask me to 'calculate 10 + 5'
- Ask me to 'recommend a movie'
- Tell me to 'remember that I like...'
- Ask 'what do you remember about me?'
- Type 'bye' to exit.
-------------------------
Alex: recommend a movie
Chatbot: What genre of movie do you like? (e.g., sci-fi, comedy)
You: sci-fi
Chatbot: For sci-fi, I'd recommend 'The Matrix'.
Alex: remember that my favorite color is blue
Chatbot: Got it! I'll remember that you said 'my favorite color is blue'.
Alex: what do you remember about me?
Chatbot: I remember you told me that 'my favorite color is blue'.
Alex: calculate 100 / 4
Chatbot: The result is 25.0.
Alex: bye
Chatbot: Goodbye, Alex! It was nice chatting.