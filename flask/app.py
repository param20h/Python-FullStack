from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!"

@app.route('/welcome')
def welcome():
    return "<h1>Welcome!</h1><p>This is HTML content</p>"

@app.route('/user/<username>')
def show_user(username):
    return f"Hello, {username}!"

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f"Post ID: {post_id}"

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        return f"Logged in as {username}"
    return '''
        <form method="post">
            <input type="text" name="username" placeholder="Username">
            <input type="password" name="password" placeholder="Password">
            <input type="submit" value="Login">
        </form>
    '''

@app.route('/search')
def search():
    query = request.args.get('q','No query provided')
    return f"Searching for: {query}"

@app.route('/api/data')
def get_data():
    data = {
        'name' : 'John',
        'age' : 30,
        'city' : 'New York'
    }
    return jsonify(data)

@app.route('/old-page')
def old_page():
    return redirect(url_for('home'))

@app.errorhandler(404)
def page_not_found(e):
    return "<h1>404 - Page Not Found</h1>", 404

@app.errorhandler(500)
def internal_error(e):
    return "<h1> 500 - Internal Server Error</h1>", 500

@app.route('/template')
def template_example():
    return render_template('index.html', title='My Page', user= 'Alice')

@app.route('/about')
@app.route('/info')
def about():
    return "This is the about page"

@app.route('/greet/')
@app.route('/greet/<name>')
def greet(name=None):
    if name:
        return f"Hello, {name}!"
    return "Hello, Guest!"

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)