from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

CORRECT_LOGIN = "admin"
CORRECT_PASSWORD = "12345"

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username == CORRECT_LOGIN and password == CORRECT_PASSWORD:
            return redirect(url_for('me'))
        else:
            error = "Неверный логин или пароль!"
            
    return render_template('login.html', error=error)

@app.route('/me')
def me():
    my_name = "Ваше Имя"
    return render_template('index.html', name=my_name)

@app.route('/about')
def about():
    facts = [
        "Я учусь на программиста.",
        "Люблю пить кофе по утрам.",
        "Мой любимый язык — Python."
    ]
    return render_template('about.html', facts=facts)

if __name__ == '__main__':
    app.run(debug=True)
