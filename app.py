from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/profile/borrower')
def profile_b(): 
    return "profile borrower"
if __name__ == '__main__':
    app.run(debug=True)  