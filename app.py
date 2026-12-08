from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
<<<<<<< HEAD
@app.route('/profile/borrower')
def profile_b(): 
    return "profile borrower"
=======
@app.route('/plan')
def plan(): 
    return "plan"
>>>>>>> parent of 9c29e27 (update default)
if __name__ == '__main__':
    app.run(debug=True)  