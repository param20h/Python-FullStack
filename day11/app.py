from flask import Flask

app = Flask(__name__)

@app.route('/')
def page():
    return "Hello, Flask!"

@app.route("/home")
def home():
    return "You are in Home"

@app.route("/about")
def about():
    return "You are on the about page"

@app.route("/contact")
def contact():
    return "<h1>Fill the Contact Information</h1><br><h3>Phone number:</h3>"

@app.route("/login")
def login():
    return "You are on the about to login into the website"

@app.route("/signup")
def signup():
    return "You are on the about to signup on the page"

@app.route("/user/<username>")
def user_profile(username):
    return f"<h1>Profile page for {username}</h1>"

@app.route("/post/<int:post_id>")
def show_post(post_id):
    return f"Post Number {post_id}"



app.run(debug=True, host='127.0.0.1', port=5000)