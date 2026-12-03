
import random
import datetime
import math

def chatbot_response(user_input):

    user_input = user_input.lower().strip()

    # Greetings
    if any(word in user_input for word in ["hello", "hi", "hey"]):
        return random.choice([
            "Hello! How can I help you?",
            "Hi! Nice to meet you.",
            "Hey! Welcome to Python AI Chatbot."
        ])

    # How are you
    elif "how are you" in user_input:
        return "I am fine! Thank you for asking. How are you?"

    # Chatbot name
    elif "your name" in user_input:
        return "My name is Python AI Chatbot."

    # Introduction
    elif "who are you" in user_input:
        return "I am a Python-based chatbot. I am here to help you!"

    # Date
    elif "date" in user_input or "today" in user_input:
        today = datetime.date.today()
        return "Today's date is " + str(today)

    # Time
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return "Current time is " + current_time

    # Day
    elif "day" in user_input:
        today = datetime.datetime.now().strftime("%A")
        return "Today is " + today

    # Jokes
    elif "joke" in user_input:
        jokes = [
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why was the computer cold? Because it left its Windows open!",
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the programmer quit his job? Because he didn't get arrays!"
        ]
        return random.choice(jokes)

    # Python information
    elif "python" in user_input:
        return """Python is a popular programming language.
It is easy to learn and used in AI, Machine Learning,
Web Development, Data Science and Automation."""

    # Java information
    elif "java" in user_input:
        return "Java is an object-oriented programming language used in software and web development."

    # HTML information
    elif "html" in user_input:
        return "HTML stands for HyperText Markup Language. It is used to create web pages."

    # CSS information
    elif "css" in user_input:
        return "CSS stands for Cascading Style Sheets. It is used to design and style web pages."

    # JavaScript information
    elif "javascript" in user_input:
        return "JavaScript is a programming language used to make websites interactive."

    # AI information
    elif "artificial intelligence" in user_input or "what is ai" in user_input:
        return "AI stands for Artificial Intelligence. It enables machines to perform tasks that normally require human intelligence."

    # Machine Learning
    elif "machine learning" in user_input:
        return "Machine Learning is a branch of AI that allows computers to learn from data."

    # Database
    elif "database" in user_input:
        return "A database is an organized collection of data. Examples include MySQL, Oracle and MongoDB."

    # Education
    elif "study" in user_input:
        return "Study regularly, prepare short notes and practice previous question papers."

    # Career
    elif "career" in user_input or "job" in user_input:
        return "Improve your programming skills, communication, projects and problem-solving abilities."

    # Motivation
    elif "motivation" in user_input or "motivational" in user_input:
        return "Believe in yourself! Every small step takes you closer to success."

    # Hobbies
    elif "hobby" in user_input:
        return "Hobbies make life interesting! Reading, drawing, coding and travelling are great hobbies."

    # Calculator
    elif "square root" in user_input:
        try:
            number = float(input("Enter a number: "))
            return "Square root is " + str(math.sqrt(number))
        except ValueError:
            return "Please enter a valid number."

    # Random number
    elif "random number" in user_input:
        return "Your random number is " + str(random.randint(1, 100))

    # Fun fact
    elif "fact" in user_input:
        facts = [
            "Python was created by Guido van Rossum.",
            "The first computer bug was an actual insect.",
            "HTML is not a programming language.",
            "Python supports object-oriented programming."
        ]
        return random.choice(facts)

    # Thank you
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome! Happy to help."

    # Help
    elif "help" in user_input:
        return """I can help you with:
1. Greetings
2. Date and Time
3. Jokes
4. Python
5. Java
6. HTML and CSS
7. Artificial Intelligence
8. Machine Learning
9. Database
10. Study Tips
11. Career Guidance
12. Motivation
13. Random Numbers
14. Fun Facts"""

    # Goodbye
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye! Have a wonderful day."

    else:
        return "Sorry, I don't understand. Type 'help' to see what I can answer."


# Main Program

print("======================================")
print("       PYTHON AI CHATBOT")
print("======================================")

print("Chatbot: Hello! Welcome to my chatbot.")
print("Chatbot: Type 'help' to see my features.")
print("Chatbot: Type 'bye' to exit.")

while True:

    user = input("\nYou: ")

    if user.lower().strip() in ["bye", "goodbye"]:
        print("Chatbot: Goodbye! Have a nice day!")
        break

    response = chatbot_response(user)

    print("Chatbot:", response)
