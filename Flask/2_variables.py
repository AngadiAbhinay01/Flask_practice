from flask import Flask, redirect, url_for
app = Flask(__name__)

@app.route('/')
def home():
    return "home page"

#interger variable
@app.route('/pass/<int:score>')
def fun(score):
    return "person is passed and marks are %d"%score
#Floating variable
@app.route('/fail/<int:score>')
def fun1(score):
    return "person is failed and marks are %d"%score
#string variable
@app.route('/results1/<int:marks>')
def fun2(marks):
    result = ""
    if marks>50:
        result = "pass"
    else:
        result = "fail"
    return result

# redirect to respective route
@app.route('/results2/<int:marks>')
def fun3(marks):
    result = ""
    if marks>50:
        return redirect(url_for('fun',score=marks))
    else:
        return redirect(url_for('fun1',score=marks))



if __name__ == "__main__":
    app.run(debug=True)