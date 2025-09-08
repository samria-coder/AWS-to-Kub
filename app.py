from flask import Flask

app = Flask (__name__)
@app.route('/')

def kub():
    return "<h1>Welcome to AWS to Kubernetes</h1>"

if __name__ == '__main__':
    app.run()
