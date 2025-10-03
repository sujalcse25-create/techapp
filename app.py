from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/register')
def register(): 
    return "Register Page"
if __name__ == '__main__':
    app.run(debug=True)  