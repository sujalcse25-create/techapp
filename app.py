from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/borrow')
def borrower(): 
    return "borrower Page"
if __name__ == '__main__':
    app.run(debug=True)  