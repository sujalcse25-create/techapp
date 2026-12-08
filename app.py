from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
    return "Hello, World!"
@app.route('/plan')
def plan(): 
    return "plan"
if __name__ == '__main__':
    app.run(debug=True)  