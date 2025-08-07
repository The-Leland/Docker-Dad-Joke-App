


from flask import Flask
import random

app = Flask(__name__)

jokes = [
    "Why don't skeletons fight each other? They don't have the guts.",
    "I only know 25 letters of the alphabet. I don't know y.",
    "Why did the scarecrow win an award? Because he was outstanding in his field.",
    "What do you call fake spaghetti? An impasta.",
    "Why did the math book look sad? Because it had too many problems."
]

@app.route('/')
def tell_joke():
    return f"<h2>{random.choice(jokes)}</h2>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)