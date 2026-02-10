from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return "Test One"

@app.route('/profile/<name>')
def profile(name):
    return render_template('profile.html',username=name)

@app.route('/user/<name>/<int:age>')
def user(name,age):
    return render_template("user.html",username=name,age=age)

app.run(debug=True)