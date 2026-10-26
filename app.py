
from flask import Flask, request
import random

app = Flask(__name__)

categories = {
    "nuanu": {
        "title": "🌴 The Mission",
        "predictions": [
            "The universe is trying to tell you about some place outside of Canggu... It starts with N and ends with U.",
            "The stars have detected enthusiasm for Nuanu. Evidence of an actual departure is still pending.",
        ]
    },
    "birthday": {
        "title": "🎁 Yulia's Birthday",
        "predictions": [
            "What are you going to get Yulia for her birthday? The universe is curious 😂😂",
            "The stars have one question: what exactly are you planning to give Yulia for her birthday? 😂 The Universe has some ideas for you 😂😂",
        ]
    },
    "bike": {
        "title": "🏍️ The NMAX Driver",
        "predictions": [
            "You said you're a good rider now. The road would like to put that statement to the test.",
            "Your riding skills are improving. Your willingness to travel for two hours remains under investigation.",
            "The stars predict a beautiful road trip. Duration: subject to approval.",
            "A true rider fears nothing. The one-hour journey is still under investigation 🤪",
        ]
    },
    
    "spain": {
        "title": "🇪🇸 Before & After Spain",
        "predictions": [
            "Before leaving Bali, you have a few side quests to complete. Nuanu is still waiting for you 😂",
            "May your friends win the election, your network grow, and all your hard work pay off. You've got this, sir! 🇪🇸✨",
            "Good luck with the campaign! May this new chapter bring you amazing opportunities and plenty of good stories ",
            "May Spain bring you success and exciting adventures. But let's be honest: Bali has a feeling this isn't goodbye forever 😂",
            "Good luck in Spain. May everything work out beautifully. And when you inevitably miss Bali, you know where to find the sunshine "
        ]
    },

    }



@app.route("/", methods=["GET", "POST"])
def home():
    selected_title = None
    prediction = None

    if request.method == "POST":
        choice = request.form.get("category")

        if choice in categories:
            selected_title = categories[choice]["title"]
            prediction = random.choice(categories[choice]["predictions"])

    buttons = ""

    for key, category in categories.items():
        buttons += f"""
        <form method="POST">
            <button type="submit" name="category" value="{key}">
                {category['title']}
            </button>
        </form>
        """

    result = ""

    if prediction:
        result = f"""
        <div class="result">
            <h2>{selected_title}</h2>
            <p>{prediction}</p>
            <p class="small">The universe has spoken. Don't ask for a refund.</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Alvaro's Fortune Teller</title>
        <style>
            body {{
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                padding: 24px;
                box-sizing: border-box;
                background: radial-gradient(circle at top, #39305f, #101126 65%);
                color: #f8f3ff;
                font-family: Arial, sans-serif;
                text-align: center;
            }}

            .container {{
                width: 100%;
                max-width: 520px;
            }}

            h1 {{
                font-size: 34px;
                margin-bottom: 12px;
            }}

            .subtitle {{
                color: #c9c2df;
                margin-bottom: 28px;
                line-height: 1.6;
            }}

            form {{
                margin: 12px 0;
            }}

            button {{
                width: 100%;
                padding: 16px;
                border: 1px solid #7766a8;
                border-radius: 14px;
                background: #292448;
                color: white;
                font-size: 16px;
                cursor: pointer;
                transition: background 0.2s, transform 0.2s;
            }}

            button:hover {{
                background: #49376c;
                transform: translateY(-2px);
            }}

            .result {{
                margin-top: 28px;
                padding: 22px;
                border: 1px solid #a78bfa;
                border-radius: 18px;
                background: #211c3c;
                line-height: 1.7;
                box-shadow: 0 0 24px #a78bfa22;
            }}

            .result h2 {{
                font-size: 20px;
            }}

            .result p {{
                font-size: 18px;
            }}

            .result .small {{
                font-size: 12px;
                color: #aaa3c4;
            }}

            .footer {{
                margin-top: 28px;
                font-size: 12px;
                color: #aaa3c4;
            }}
        </style>
    </head>
    <body>
        <main class="container">
            <h1>🔮 Your Personal Fortune Teller</h1>
            <p class="subtitle">
                Welcome, Alvaro!<br>
                Choose your destiny. No refunds.
            </p>

            {buttons}
            {result}

            <p class="footer">The stars are not responsible for your decisions ✨</p>
        </main>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
