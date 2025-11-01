from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "welcome to Flask Learning"
@app.route('/me')
def itsme():
    return "welcoming abhi for learning Flask"
@app.route('/god')
def for_god():
    return "thank you god for helping to get my job"


if __name__ == "__main__":
    app.run(debug=True)