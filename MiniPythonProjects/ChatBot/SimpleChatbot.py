import re
import string

class Chatbot:
    def __init__(self):
        self.responses = {
            "hello": "Hi there! How can I help you today?",
            "how are you": "I'm just a bunch of code, but thanks for asking!",
            "what is your name": "My name is Chatbot. What can I do for you?",
        }
        self.math_operations = {
            "add": lambda x, y: x + y,
            "subtract": lambda x, y: x - y,
            "multiply": lambda x, y: x * y,
            "divide": lambda x, y: x / y if y != 0 else "Cannot divide by zero",
        }

    def learn_response(self, question, answer):
        cleaned_question = question.lower().strip(string.punctuation)
        self.responses[cleaned_question] = answer

    def get_response(self, user_input):
        cleaned_input = user_input.lower().strip(string.punctuation)

        match = re.match(r"(add|subtract|multiply|divide) (\d+) and (\d+)", cleaned_input)
        if match:
            operation, num1, num2 = match.groups()
            num1, num2 = int(num1), int(num2)
            return self.math_operations[operation](num1, num2)

        if cleaned_input in self.responses:
            return self.responses[cleaned_input]

        return "I don't understand. Can you please rephrase?"

    def greeting(self):
        return "Hi there! How can I help you today?"

def main():
    bot = Chatbot()
    print(bot.greeting())

    while True:
        user_input = input("You: ").strip().lower()
        if user_input in ["quit", "exit"]:
            print("Goodbye!")
            break

        teach_match = re.match(r"learn: (.+) means (.+)", user_input)
        if teach_match:
            question, answer = teach_match.groups()
            bot.learn_response(question, answer)
            print(f"Chatbot: I've learned that '{question}' means '{answer}'")
        else:
            response = bot.get_response(user_input)
            print(f"Chatbot: {response}")

if __name__ == "__main__":
    main()
