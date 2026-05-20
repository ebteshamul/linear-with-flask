from flask import Flask, request
import pickle
app = Flask(__name__)

"""@app.route("/")
def pred():
    return "it is now working, go for next step, more code added"""

model = pickle.load(open("bus_fare.pkl", "rb"))

name = float(request.form.get("name"))
age = float(request.form.get("p_age"))
dis = float(request.form.get("distance"))

if __name__ == "__main__":
    app.run(debug=True)