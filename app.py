from flask import Flask

app = Flask(__name__)

@app.route('/')
def landing_page():
    return '<h2>Flask Mastery Series</h2>'

@app.route('/home')
def home():
    return '<h2>Another route</h2>'

@app.route('/my_name')
def my_name():
    return '<h2>Nalweyiso Racheal</h2>'

if __name__ == '__main__':
    app.run(debug=True)