from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    user_message = request.form.get("message", "")

    if not user_message.strip():
        reply = "ты ничего не ввёл - напиши что-нибудь!"
    else:
        reply = f"я получил твой текст: '{user_message}'. отлично! скоро добавим ai!11!!11!"
    
    return render_template("result.html", user_message=user_message, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)