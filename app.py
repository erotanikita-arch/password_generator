from flask import Flask, request, render_template_string
from password_generator import generate_password

app = Flask(__name__)

PAGE = """
<!doctype html>
<html lang="ru">
<head><meta charset="utf-8"><title>Генератор паролей</title></head>
<body>
  <h1>Генератор паролей</h1>
  <form method="post">
    <label>Длина: <input type="number" name="length" value="16" min="4" max="128"></label>
    <label><input type="checkbox" name="use_upper" checked> Заглавные буквы</label>
    <label><input type="checkbox" name="use_symbols" checked> Символы</label>
    <button type="submit">Сгенерировать</button>
  </form>
  {% if password %}
    <p>Пароль: <code>{{ password }}</code></p>
  {% endif %}
  {% if error %}
    <p style="color:red">{{ error }}</p>
  {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def index():
    password, error = None, None
    if request.method == "POST":
        try:
            length = int(request.form.get("length", 16))
            password = generate_password(
                length,
                use_upper="use_upper" in request.form,
                use_symbols="use_symbols" in request.form,
            )
        except ValueError as e:
            error = str(e)
    return render_template_string(PAGE, password=password, error=error)


if __name__ == "__main__":
    app.run(debug=True)