from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
	Hello, I am Tejas Jadhav.
	PRN: 260840128021
		"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8100)
