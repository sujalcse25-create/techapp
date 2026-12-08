from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/validate')
def register(): 
    return "Validate Page"
if __name__ == '__main__':
    app.run(debug=True)  