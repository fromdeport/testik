from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    # Flask будет искать файл в папке templates
    return render_template('index.html')

if __name__ == '__main__':
    # Запуск сервера с включенным режимом отладки
    app.run(debug=True)