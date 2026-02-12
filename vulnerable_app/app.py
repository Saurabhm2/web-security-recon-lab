from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Fake Bank Home</h1>"

@app.route("/admin-test")
def admin():
    return "<h2>Admin Test Panel</h2>"

@app.route("/backup.zip")
def backup():
    return "Fake backup file content"

@app.route("/bank-deposit", methods=["GET"])
def deposit_form():
    return '''
    <form method="POST" action="/deposit">
        Amount: <input name="amount"/>
        <button type="submit">Deposit</button>
    </form>
    '''

@app.route("/deposit", methods=["POST"])
def deposit():
    amount = request.form.get("amount")
    return f"Deposited: {amount}"

if __name__ == "__main__":
    app.run(port=3000)
