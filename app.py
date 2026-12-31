from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Записи дневника храним как словари вида {заголовок: значение}
notes = [
    {
        "title": "Старт в программировании",
        "text": "Начал учить Python. Разобрал переменные, условия и циклы — это оказалось проще, чем казалось.",
        "words": 120,
    },
    {
        "title": "Первый репозиторий на GitHub",
        "text": "Создал свой репозиторий, впервые сделал commit и push. Git больше не пугает.",
        "words": 90,
    },
]

# Темы для таблицы прогресса: 8 колонок
topics = ["Python", "Git и GitHub", "HTML", "CSS", "Flask", "SQL", "JavaScript", "Деплой"]

# Строки таблицы тем: время, доля заданий и комментарий по каждой теме
progress = {
    "Время выполнения задания": ["2 недели", "1 неделя", "3 дня", "", "", "", "", ""],
    "Доля выполненных заданий": ["100%", "100%", "50%", "", "", "", "", ""],
    "Комментарий": ["База освоена", "Пушу без страха", "Учу разметку и формы", "", "", "", "", ""],
}


@app.route("/")
@app.route("/index.html")
def index():
    # Главная страница «Дневник программиста»: базовый шаблон + записи из словарей
    return render_template("index.html", notes=notes, topics=topics, progress=progress)


@app.route("/add_note", methods=["GET", "POST"])
def add_note():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        text = request.form.get("text", "").strip()
        words = request.form.get("words", "0")
        if title and text:
            # Сохраняем данные формы в словарь и добавляем в дневник
            notes.append({"title": title, "text": text, "words": int(words)})
        return redirect("/")
    # Страница с формой добавления: наследует базовый шаблон
    return render_template("add_note.html")


if __name__ == "__main__":
    app.run(debug=True)
