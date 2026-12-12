from flask import Flask, render_template

app = Flask(__name__)

movies = [
    {
        "id": 1,
        "title": "Интерстеллар",
        "year": 2014,
        "rating": 8.7,
        "genre": "Фантастика",
        "description": "История о путешествии группы исследователей сквозь червоточину в поисках нового дома для человечества."
    },
    {
        "id": 2,
        "title": "Матрица",
        "year": 1999,
        "rating": 8.5,
        "genre": "Боевик",
        "description": "Хакер узнаёт, что мир — это иллюзия, созданная машинами, и присоединяется к сопротивлению."
    },
    {
        "id": 3,
        "title": "Шрек",
        "year": 2001,
        "rating": 8.1,
        "genre": "Комедия",
        "description": "Огр отправляется в путешествие, чтобы спасти принцессу и вернуть свой покой."
    },
    {
        "id": 4,
        "title": "Начало",
        "year": 2010,
        "rating": 8.8,
        "genre": "Триллер",
        "description": "Профессиональный вор внедряется в сны людей, чтобы украсть или изменить их идеи."
    },
    {
        "id": 5,
        "title": "Зеленая миля",
        "year": 1999,
        "rating": 9.1,
        "genre": "Драма",
        "description": "Тюремный надзиратель сталкивается с заключённым, обладающим сверхъестественным даром."
    }
]

@app.route("/")
def index():
    return render_template("index.html", movies=movies)

@app.route("/movie/<int:movie_id>")
def movie_page(movie_id):
    for movie in movies:
        if movie["id"] == movie_id:
            return render_template("movie.html", movie=movie)
    return "Фильм не найден", 404

if __name__ == "__main__":
    app.run(debug=True)
