from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', a=1, b=3, c=2)

@app.route('/calc/<float:num1>/<op>/<float:num2>/')
def calc(num1, op, num2):
    return render_template('index.html', num1=num1, op=op, num2=num2)

if __name__ == '__main__':
    app.run(debug=True)
