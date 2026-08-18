from flask import Flask, render_template, request, session, redirect
app = Flask(__name__)
app.secret_key = "operation-blackout-demo-key"

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/crypto", methods=["GET", "POST"])
def crypto():
    message = None
    success = False

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()

        if answer == "CYSCOM{base64_is_just_encoding}":
            success = True
            message = "✓ Correct! You decoded the intercepted message."
        else:
            message = "✗ Incorrect. Try decoding the message."

    return render_template(
        "crypto.html",
        message=message,
        success=success
    )

@app.route("/crypto/challenge2", methods=["GET", "POST"])
def crypto_challenge2():
    message = None
    success = False

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()

        if answer == "CYSCOM{caesar_is_easy}":
            success = True
            message = "✓ Correct! The second transmission has been decrypted."
        else:
            message = "✗ Incorrect. Every letter has been shifted by the same amount."

    return render_template(
        "crypto_challenge2.html",
        message=message,
        success=success
    )

@app.route("/crypto/challenge3", methods=["GET", "POST"])
def crypto_challenge3():
    message = None
    success = False

    if request.method == "POST":
        answer = request.form.get("answer", "").strip()

        if answer == "CYSCOM{x0r_is_simple}":
            success = True
            message = "✓ Correct! You recovered the final intercepted message."
        else:
            message = "✗ Incorrect. XOR the ciphertext using the provided key."

    return render_template(
        "crypto_challenge3.html",
        message=message,
        success=success
    )

@app.route("/idor", methods=["GET", "POST"])
def idor():
    message = None

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username == "Nihaara" and password == "blackout":
            session["user_id"] = 1001
            session["username"] = "Nihaara"

            return redirect("/idor/profile/1001")

        message = "✗ Invalid credentials."

    return render_template("idor.html", message=message)

@app.route("/idor/profile/<int:user_id>")
def idor_profile(user_id):

    profiles = {
        1001: {
            "name": "Nihaara",
            "department": "Cybersecurity",
            "role": "Intern",
            "note": "Your assigned employee profile."
        },
        1002: {
            "name": "Kreesh",
            "department": "Security Operations",
            "role": "Analyst",
            "note": "Internal investigation reference: RESTRICTED"
        }
    }

    profile = profiles.get(user_id)

    if profile is None:
        return "Profile not found", 404

    return render_template(
        "idor_profile.html",
        user_id=user_id,
        profile=profile
    )

if __name__ == "__main__":
    app.run(debug=True)