# 간단한 테스트용 Flask 앱
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return "Root - OK"

@app.route('/survey')
def survey():
    return "Survey - OK"

@app.route('/signup')
def signup():
    return "Signup - OK"

@app.route('/home')
def home():
    return "Home - OK"

if __name__ == '__main__':
    print("=" * 50)
    print("Testing all routes:")
    print("http://localhost:5000/")
    print("http://localhost:5000/survey")
    print("http://localhost:5000/signup")
    print("http://localhost:5000/home")
    print("=" * 50)
    app.run(debug=True, port=5000)