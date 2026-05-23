from flask import Flask
from flask import render_template
from flask import request

from automation import apply_jobs

app = Flask(__name__)

@app.route("/")
def home():

    return render_template(
        "index.html"
    )

@app.route("/start", methods=["POST"])
def start():

    role = request.form["role"]

    apply_jobs(role)

    return f"""
    <html>

    <body style='font-family:Arial;
                 text-align:center;
                 padding-top:100px;
                 background:#f4f4f4;'>

    <div style='background:white;
                width:400px;
                margin:auto;
                padding:40px;
                border-radius:10px;
                box-shadow:0px 0px 10px gray;'>

    <h1>
    Automation Completed
    </h1>

    <p>
    Job Search Completed Successfully
    </p>

    <p>
    Searched Role:
    <b>{role}</b>
    </p>

    <a href='/'>
        Go Back
    </a>

    </div>

    </body>

    </html>
    """

if __name__ == "__main__":

    app.run(debug=True)