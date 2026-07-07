from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "DeployHub Test Successful!"

if __name__ == "__main__":
    app.run(port=5002)
