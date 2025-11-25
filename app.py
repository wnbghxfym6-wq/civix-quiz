from flask import Flask, render_template, request

app = Flask(__name__)

# ------------------------------------------
# QUESTIONS
# ------------------------------------------
questions = [
    {"id": 1, "text": "The federal minimum wage should be increased."},
    {"id": 2, "text": "Healthcare should be primarily provided by the government."},
    {"id": 3, "text": "Taxes on high-income individuals should be raised."},
    {"id": 4, "text": "Environmental regulations on businesses should be stricter."},
    {"id": 5, "text": "Immigration laws should be more restrictive."},
    {"id": 6, "text": "Government should invest more in public transportation."},
    {"id": 7, "text": "Defense/military spending should be increased."},
    {"id": 8, "text": "College education should be heavily subsidized or free."},
    {"id": 9, "text": "There should be stronger background checks for firearm purchases."},
    {"id": 10, "text": "The government should prioritize balanced budgets over new programs."},
]

# ------------------------------------------
# 10 POLITICIANS W/ STANCES (1–5 per question)
# ------------------------------------------
politicians = {
    "Alex Rivera":      [5, 4, 4, 5, 2, 5, 2, 5, 5, 3],
    "Jordan Blake":     [3, 3, 3, 3, 3, 3, 3, 3, 3, 3],
    "Casey Nguyen":     [2, 2, 2, 4, 1, 4, 2, 4, 4, 2],
    "Taylor Morgan":    [4, 5, 4, 5, 2, 5, 2, 5, 5, 2],
    "Riley Patel":      [1, 1, 1, 2, 4, 2, 4, 2, 2, 5],
    "Samir Lopez":      [2, 2, 2, 3, 4, 3, 4, 3, 3, 4],
    "Harper Chen":      [5, 5, 5, 5, 1, 5, 1, 5, 5, 1],
    "Quinn Douglas":    [1, 1, 1, 1, 5, 1, 5, 1, 1, 5],
    "Emerson Scott":    [4, 3, 4, 4, 3, 4, 3, 4, 4, 3],
    "Dakota Brooks":    [2, 3, 2, 2, 4, 2, 4, 2, 2, 4],
}

# ------------------------------------------
# SCORING FUNCTION
# ------------------------------------------
def calculate_scores(answers):
    scores = {}
    max_per_question = 5

    for name, stances in politicians.items():
        total = 0

        for idx, q in enumerate(questions):
            qid = q["id"]
            user_val = answers.get(qid, 3)     # default neutral
            pol_val = stances[idx]

            total += max_per_question - abs(user_val - pol_val)

        scores[name] = total

    return scores

# ------------------------------------------
# ROUTES
# ------------------------------------------
@app.route("/")
def home():
    return render_template("home.html", active_page="home")


@app.route("/survey", methods=["GET", "POST"])
def survey():
    if request.method == "POST":
        answers = {}

        for k, v in request.form.items():
            # Expect names like "q1", "q2", etc.
            if k.startswith("q"):
                qid = int(k[1:])  # strip the "q" -> "1"
            else:
                qid = int(k)      # just in case you ever use plain numbers

            answers[qid] = int(v)

        # Score them
        scores = calculate_scores(answers)

        # Sort best to worst
        sorted_scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        # Best match name
        best_match = sorted_scores[0][0]

        # Percent match calculation
        max_score = len(questions) * 5
        match_percent = int((sorted_scores[0][1] / max_score) * 100)

        return render_template(
            "results.html",
            best_match=best_match,
            match_percent=match_percent,
            scores=sorted_scores,
            questions=questions,
            answers=answers,
            active_page="survey"
        )

    return render_template("survey.html", questions=questions, active_page="survey")


@app.route("/about")
def about():
    return render_template("about.html", active_page="about")


@app.route("/contact")
def contact():
    return render_template("contact.html", active_page="contact")


# ------------------------------------------
# RUN SERVER
# ------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
