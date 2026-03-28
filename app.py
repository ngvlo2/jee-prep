from flask import Flask, render_template_string, request, redirect
import random

app = Flask(__name__)

score = 0
attempted = 0
difficulty = "easy"

# ---------------- QUESTION GENERATOR ----------------
def generate_question(diff):
    subject = random.choice(["Math", "Physics", "Chemistry"])
    q, a, sol = "", "", ""

    # -------- MATH --------
    if subject == "Math":
        x = random.randint(1, 10)
        if diff == "easy":
            q = f"[Math Easy] Derivative of {x}x^2"
            a = f"{2*x}x"
            sol = f"Power rule: d/dx(ax^2)=2ax → {2*x}x"

        elif diff == "medium":
            q = f"[Math Medium] ∫ {x}x dx"
            a = f"{x/2}x^2"
            sol = f"∫ x dx = x²/2 → {x}(x²/2) = {x/2}x²"

        else:
            q = f"[Math Hard] lim x→0 sin({x}x)/({x}x)"
            a = "1"
            sol = "Standard limit sin(kx)/(kx)=1"

    # -------- PHYSICS --------
    elif subject == "Physics":
        f = random.randint(1, 10)
        d = random.randint(1, 10)

        if diff == "easy":
            q = f"[Physics Easy] Work if F={f}, d={d}"
            a = str(f*d)
            sol = f"W = F×d = {f*d} J"

        elif diff == "medium":
            q = f"[Physics Medium] Force if W={f*d}, d={d}"
            a = str(f)
            sol = f"F = W/d = {f}"

        else:
            q = "[Physics Hard] g ≈ ? m/s^2"
            a = "9.8"
            sol = "g ≈ 9.8 m/s²"

    # -------- CHEMISTRY --------
    else:
        if diff == "easy":
            q = "[Chem Easy] pH of neutral solution"
            a = "7"
            sol = "Neutral → pH = 7"

        elif diff == "medium":
            q = "[Chem Medium] Avogadro number"
            a = "6.022e23"
            sol = "6.022 × 10^23"

        else:
            q = "[Chem Hard] Strong acid pH?"
            a = "<7"
            sol = "Strong acids → pH < 7"

    return q, a, sol


# ---------------- ROUTES ----------------
@app.route("/", methods=["GET", "POST"])
def home():
    global score, attempted, difficulty, q, ans, sol

    if "q" not in globals():
        q, ans, sol = generate_question(difficulty)

    message = ""

    if request.method == "POST":
        if "difficulty" in request.form:
            difficulty = request.form.get("difficulty")
            q, ans, sol = generate_question(difficulty)
            return redirect("/")

        user = request.form.get("answer")
        attempted += 1

        if user and user.lower() == ans.lower():
            score += 4
            message = "✅ Correct"
        else:
            score -= 1
            message = "❌ Wrong"

    return render_template_string("""
    <html>
    <head>
        <title>JEE Prep Arena</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(135deg, #4f46e5, #9333ea);
                color: white;
                text-align: center;
            }
            .box {
                background: white;
                color: black;
                padding: 20px;
                margin: 40px auto;
                width: 420px;
                border-radius: 20px;
                box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            }
            button {padding:10px 20px; margin:5px; border:none; border-radius:10px; background:#6366f1; color:white;}
            input {padding:10px; width:80%; margin:10px; border-radius:10px;}
        </style>
    </head>
    <body>
        <h1>🚀 JEE Prep Arena</h1>

        <div>⏳ Time Left: <span id="timer">10:00</span></div>

        <div class="box">

            <form method="POST">
                <button name="difficulty" value="easy">Easy</button>
                <button name="difficulty" value="medium">Medium</button>
                <button name="difficulty" value="hard">Hard</button>
            </form>

            <h3>{{q}}</h3>

            <form method="POST">
                <input name="answer" placeholder="Enter answer" required />
                <br>
                <button type="submit">Submit</button>
            </form>

            <p>{{message}}</p>

            {% if message %}
                <p><b>Answer:</b> {{ans}}</p>
                <p><b>Solution:</b> {{sol}}</p>
                <a href="/next"><button>Next</button></a>
            {% endif %}

            <hr>
            <p>Score: {{score}}</p>
            <p>Attempted: {{attempted}}</p>
        </div>

        <script>
            let time = 600;
            setInterval(() => {
                if (time > 0) {
                    time--;
                    let m = Math.floor(time / 60);
                    let s = time % 60;
                    document.getElementById("timer").innerText = m + ":" + (s<10?"0":"") + s;
                }
            }, 1000);
        </script>

    </body>
    </html>
    """, q=q, ans=ans, sol=sol, message=message, score=score, attempted=attempted)


@app.route("/next")
def next_q():
    global q, ans, sol
    q, ans, sol = generate_question(difficulty)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)


import os
app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000))) 
