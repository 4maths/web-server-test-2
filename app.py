from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "Hello World"

@app.route('/param/<int:value>')
def param(value):
    return f"Giá trị nhận được là: {value}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)


