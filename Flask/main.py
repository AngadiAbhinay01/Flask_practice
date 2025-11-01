from flask import Flask, redirect, url_for, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/results/<int:marks>')
def results(marks):
    if marks > 50:
        result = {"status": "Pass", "marks": marks}
    else:
        result = {"status": "Fail", "marks": marks}
    return render_template("results.html", result=result)


@app.route('/submit', methods=['POST', 'GET'])   
def fun():
    if request.method == 'POST':
        science = int(request.form['science'])
        maths = int(request.form['maths'])
        c = int(request.form['c'])
        ds = int(request.form['ds'])  
        total_score = (science + maths + c + ds) // 4  
        return redirect(url_for('results', marks=total_score))
    else:
        return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)
