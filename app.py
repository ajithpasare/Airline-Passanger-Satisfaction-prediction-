from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Airline Passenger Satisfaction Prediction</h1>"

if __name__ == '__main__':
    app.run(debug=True)
    from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <h1>Airline Passenger Satisfaction Prediction</h1>
    <p>Welcome to our prediction system!</p>
    """

if __name__ == '__main__':
    app.run(debug=True)
    /Predict Route
python app.py


    