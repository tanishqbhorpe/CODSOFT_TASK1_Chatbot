
import re
import operator
from datetime import datetime


# ---------------- HELPER FUNCTION ----------------

def matches(patterns, text):
    return any(re.search(pattern, text) for pattern in patterns)


# ---------------- CALCULATOR ----------------

def calculate(text):
    pattern = r"^\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*\??\s*$"
    match = re.match(pattern, text)

    if not match:
        return None

    a = float(match.group(1))
    op = match.group(2)
    b = float(match.group(3))

    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv
    }

    if op == "/" and b == 0:
        return "Division by zero is not possible."

    result = operations[op](a, b)

    if result.is_integer():
        result = int(result)

    return f"The answer is {result}."


# ---------------- MAIN CHATBOT ----------------

def get_response(user_input, user_name=None):

    text = user_input.lower().strip()
    text = re.sub(r"[^\w\s.+*/?'-]", " ", text)
    text = re.sub(r"\s+", " ", text)

    if not text:
        return "Please type something so I can help you!"

    # 1. PERSONAL NAME
    if matches([
        r"\bwhat is my name\b",
        r"\bwhats my name\b",
        r"\bwho am i\b"
    ], text):
        return (
            f"Your name is {user_name}! 😊"
            if user_name
            else "I don't know your name yet. Tell me your name first!"
        )

    # 2. GREETINGS
    elif matches([
        r"\b(hi|hello|hey)\b",
        r"\bgood morning\b",
        r"\bgood afternoon\b",
        r"\bgood evening\b"
    ], text):
        return (
            f"Hello, {user_name}! 👋 How can I help you?"
            if user_name
            else "Hello! 👋 Welcome to CODSOFT Bot. How can I help you?"
        )

    # 3. GENERAL CONVERSATION
    elif matches([r"\bhow are you\b", r"\bhow are you doing\b"], text):
        return "I'm doing great! 😊 Thanks for asking. How are you?"

    elif matches([r"\bwhat s up\b", r"\bwhats up\b"], text):
        return "Not much! I'm here and ready to chat. What's happening with you?"

    elif matches([r"\bare you happy\b"], text):
        return "I don't experience happiness like humans, but I'm always ready to help! 😊"

    elif matches([r"\bcan we talk\b"], text):
        return "Of course! 😊 I'm here to chat. What would you like to talk about?"

    elif matches([r"\bare you a human\b", r"\bare you human\b"], text):
        return "No, I'm a computer program designed to simulate a conversation using predefined rules."

    elif matches([r"\bdo you have feelings\b"], text):
        return "I don't have feelings or emotions, but I can understand conversational language and respond to you."

    # 4. PERSONAL QUESTIONS
    elif matches([r"\bdo you remember me\b"], text):
        return (
            f"Yes! I remember your name is {user_name} during this session. 😊"
            if user_name
            else "I don't know you yet. Tell me your name and let's get started!"
        )

    elif matches([r"\bwho created you\b", r"\bwho made you\b"], text):
        return "I was developed by Tanishq Bhorpe as part of the CODSOFT Artificial Intelligence Internship."

    elif matches([r"\bhow old are you\b"], text):
        return "I'm a software chatbot, so I don't have a human age!"

    elif matches([r"\bwhere are you from\b"], text):
        return "I live in the digital world! I'm a Python-based chatbot running through a Streamlit application."

    elif matches([r"\bwhat is your favourite colour\b", r"\byour favorite color\b"], text):
        return "I don't have personal preferences, but purple is a great choice! 💜"

    # 5. EDUCATION AND TECHNOLOGY
    elif matches([r"\bwhat is science\b", r"\bexplain science\b"], text):
        return "Science is the systematic study of the natural world through observation, experimentation and evidence."

    elif matches([r"\bcomputer science\b"], text):
        return "Computer Science is the study of computers, algorithms, programming, software, data structures and computational systems."

    elif matches([r"\bwhat is programming\b", r"\bexplain programming\b"], text):
        return "Programming is the process of writing instructions in a programming language to make computers perform specific tasks."

    elif matches([r"\bwhat is python\b", r"\bpython\b"], text):
        return "Python is a high-level, interpreted programming language widely used in AI, Machine Learning, automation, data science and web development."

    elif matches([r"\bneural network\b"], text):
        return "A Neural Network is a computational model inspired by the human brain. It consists of interconnected artificial neurons that learn patterns from data."

    elif matches([r"\brobotics\b", r"\bwhat is a robot\b"], text):
        return "Robotics is a field of engineering and computer science focused on designing, building and programming robots to perform tasks."

    elif matches([r"\bartificial intelligence\b", r"\bwhat is ai\b", r"\bexplain ai\b"], text):
        return "Artificial Intelligence (AI) enables machines to perform tasks that typically require human intelligence, such as learning, reasoning and problem-solving."

    elif matches([r"\bmachine learning\b", r"\bwhat is ml\b", r"\bexplain ml\b"], text):
        return "Machine Learning (ML) is a subset of AI that enables computers to learn patterns from data and make predictions or decisions."

    elif matches([r"\bdeep learning\b"], text):
        return "Deep Learning is a subset of Machine Learning that uses multi-layered artificial neural networks to learn complex patterns."

    elif matches([r"\bnatural language processing\b", r"\bnlp\b"], text):
        return "Natural Language Processing (NLP) is a field of AI that helps computers understand, interpret and process human language."

    # 6. ENTERTAINMENT
    elif matches([r"\btell me a joke\b", r"\bjoke\b", r"\bmake me laugh\b"], text):
        return "Why do programmers prefer dark mode? Because light attracts bugs! 😂"

    elif matches([r"\btell me a fun fact\b", r"\bfun fact\b"], text):
        return "Fun fact: Honey never spoils when stored properly. Archaeologists have found ancient honey that remained preserved for thousands of years!"

    elif matches([r"\bfavourite superhero\b", r"\bfavorite superhero\b"], text):
        return "I don't have personal favourites, but Spider-Man, Iron Man and Batman are popular superheroes! 🦸"

    elif matches([r"\brecommend a movie\b", r"\bsuggest a movie\b"], text):
        return "If you enjoy science fiction, try Interstellar! It's a fascinating film about space, time and exploration. 🎬"

    elif matches([r"\bcan you sing\b", r"\bsing a song\b"], text):
        return "🎵 I'm a little chatbot, running on Python, answering your questions, one rule at a time! 🎵"

    elif matches([r"\btell me a story\b", r"\bstory\b"], text):
        return (
            "Once upon a time, a small robot wanted to learn everything about the world. "
            "It asked questions, studied data and improved every day. "
            "Eventually, it became a helpful assistant. The lesson? Keep learning! 🤖"
        )

    # 7. PRACTICAL QUESTIONS
    elif re.search(r"\d\s*[+\-*/]\s*\d", text):
        result = calculate(text)
        if result:
            return result

    elif matches([r"\bconvert\b"], text):
        conversion = re.search(
            r"(\d+(?:\.\d+)?)\s*(kilometres?|kilometers?|km)\b.*\b(metres?|meters?|m)\b",
            text
        )

        if conversion:
            value = float(conversion.group(1))
            result = value * 1000
            return f"{value:g} kilometres = {result:g} metres."

        return "I currently support kilometres to metres conversion. Try: Convert 100 kilometres to metres."

    elif matches([r"\bwhat should i learn for ai\b", r"\blearn for ai\b"], text):
        return "Start with Python, mathematics, statistics, data handling, Machine Learning and Deep Learning. Then build practical AI projects!"

    elif matches([r"\bbecome a programmer\b", r"\bhow can i become a programmer\b"], text):
        return "Start with one programming language such as Python, learn problem-solving and data structures, build projects and practise consistently."

    # 8. DATE AND TIME
    elif matches([r"\btime\b"], text):
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."

    elif matches([r"\bdate\b", r"\btoday\b"], text):
        return f"Today's date is {datetime.now().strftime('%d %B %Y')}."

    # 9. GOODBYE AND THANKS
    elif matches([r"\bthank you\b", r"\bthanks\b", r"\bthx\b"], text):
        return "You're welcome! 😊 Happy to help."

    elif matches([r"\bbye\b", r"\bgoodbye\b", r"\bsee you\b", r"\bexit\b"], text):
        return "Goodbye! 👋 It was nice chatting with you. Have a great day!"

    # 10. WORLD EVENTS / UNPREDICTABLE QUESTIONS
    elif matches([r"\bwho will win\b.*\bfifa world cup\b"], text):
        return "I can't reliably predict the winner of the next FIFA World Cup. Football results are uncertain! ⚽"

    # 11. UNKNOWN QUESTIONS
    else:
        return (
            "That's an interesting question! 🤔 I don't have a predefined "
            "response for it yet. Try asking me about Python, AI, science, "
            "technology or entertainment."
        )
