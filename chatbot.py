import datetime
import random
import wikipedia
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.datetime.now().strftime("%d-%m-%Y")

def solve_math(expression):
    try:
        result = eval(expression)
        return f"The answer is {result}"
    except:
        return "Sorry, I couldn't solve that."

def get_wikipedia_summary(query):
    try:
        clean_query = query.replace(".", "").strip()
        results = wikipedia.search(clean_query)

        if not results:
            return "Sorry, I couldn't find anything on that."

        try:
            page = wikipedia.page(results[0], auto_suggest=True)
            summary = wikipedia.summary(page.title, sentences=2, auto_suggest=True)
            return summary
        except:
            summary = wikipedia.summary(results[0], sentences=2, auto_suggest=True)
            return summary

    except Exception as e:
        return f"Error fetching Wikipedia info: {e}"

def analyze_mood(text):
    sentiment = sia.polarity_scores(text)
    if sentiment['compound'] <= -0.3:
        return "😟 I sense sadness. Stay strong, better days are coming!"
    elif sentiment['compound'] >= 0.3:
        return "😊 You sound happy! Keep spreading positivity."
    else:
        return "🙂 You seem neutral. Wishing you a peaceful day."

def chatbot_response(user_input):
    text = user_input.lower()

    # Exit
    if text in ["exit", "quit", "bye"]:
        return "👋 Goodbye! Have a nice day."

    # Greetings
    if text in ["hi", "hello", "hey", "hlo", "hii"]:
        return "Hello 👋 How can I help you today?"

    # Mood
    if "i feel" in text or "i am" in text:
        return analyze_mood(text)

    # Time/Date
    if "time" in text:
        return f"⏰ Current time: {get_time()}"
    if "date" in text:
        return f"📅 Today's date: {get_date()}"

    # Math
    if text.startswith("calculate"):
        expr = text.replace("calculate", "").strip()
        return solve_math(expr)

    # Wikipedia
    if text.startswith("who is") or text.startswith("what is"):
        query = text.replace("who is", "").replace("what is", "").strip()
        return get_wikipedia_summary(query)

    # Fun
    if "toss a coin" in text:
        return f"🪙 It's {random.choice(['Heads', 'Tails'])}!"
    if "roll a dice" in text:
        return f"🎲 You got {random.randint(1, 6)}"

    # Default reply
    return "I'm not sure I understood that 🤔 Try asking about time, news, wiki, or math."

def chat_with_bot():
    print("🤖 Hello, I am your Advanced Chatbot! (type 'exit' to quit)\n")
    while True:
        user_input = input("You: ")
        response = chatbot_response(user_input)
        print(f"Bot: {response}")
        if response.startswith("👋 Goodbye"):
            break

if __name__ == "__main__":
    chat_with_bot()
