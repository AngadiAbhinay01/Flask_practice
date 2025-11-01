from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index_1.html')

@app.route('/results/<int:marks>')
def fun(marks):
    if marks > 50:
        res = {"status": "Pass", "marks": marks}
    else:
        res = {"status": "Fail", "marks": marks}
    return render_template("results_1.html", result=res)

@app.route('/submit', methods=['POST', 'GET'])
def fun1():
    if request.method == 'POST':
        science = int(request.form['science'])
        maths = int(request.form['maths'])
        c = int(request.form['c'])
        ds = int(request.form['ds'])
        total_marks = (science+maths+c+ds)//4

        return redirect(url_for('fun',marks=total_marks))
    else:
        return(redirect(url_for('home')))

if __name__ == "__main__":
    app.run(debug=True)