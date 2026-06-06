from flask import Flask, request, render_template, jsonify
import pickle
app = Flask(__name__, template_folder = "template")


model = pickle.load(open("model/bus_fare.pkl", "rb"))

@app.route("/", methods = ["GET","POST"])
def predict():
    return render_template("index.html") 

@app.route("/predict", method = [ "POST"])
def predict():
    name = float(request.form.get('name'))
    age = float(request.form.get('p_age'))
    distance = float(request.form.get('distance'))

    data = [[name, age, distance]]
    pred = model.predict(data)

    return render_template("index.html", prediction_text = f"price is {pred}")


if __name__ == "__main__":
    app.run(debug=True)