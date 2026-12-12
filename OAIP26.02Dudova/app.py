from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    number = 2.5 
    doubled = number * 2
    text = f"Ваше число {number}, умноженное на 2: {doubled}"
    return render_template('index.html', number=doubled, text=text)

@app.route('/circle/<float:r>')
def circle(r):
    return render_template('index.html', r=r, pi=3.14)

if __name__ == '__main__':
    app.run(debug=True)
