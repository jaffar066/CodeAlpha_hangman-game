from flask import Flask, render_template, request, session, redirect
import random
from words import word_list

app = Flask(__name__)
app.secret_key = "secret123"


# 🔁 Reset route
@app.route("/reset")
def reset():
    session.clear()
    return redirect("/")


# 🎮 Main game route
@app.route("/", methods=["GET", "POST"])
def home():

    # Initialize game
    if "word" not in session:
        session["word"] = random.choice(word_list)
        session["guessed"] = []
        session["lives"] = 6

    word = session["word"]
    guessed = session["guessed"]
    lives = session["lives"]

    if request.method == "POST":
        guess = request.form.get("letter", "").lower()

        if guess and guess not in guessed:
            guessed.append(guess)

            if guess not in word:
                lives -= 1

    # Save session
    session["guessed"] = guessed
    session["lives"] = lives

    # Build display
    display = []
    for letter in word:
        if letter in guessed:
            display.append(letter)
        else:
            display.append("_")

    display_word = " ".join(display)

    # Win / Lose message
    message = ""
    if "_" not in display:
        message = "🎉 You Win!"
    elif lives == 0:
        message = f"💀 You Lost! Word was: {word}"

    return render_template(
        "index.html",
        word=display_word,
        lives=lives,
        guessed=guessed,
        message=message,
        words=word_list
    )


if __name__ == "__main__":
    app.run(debug=True)