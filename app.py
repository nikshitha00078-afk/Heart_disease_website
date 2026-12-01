from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained Random Forest model
with open("heart-disease-RF-model.pkl", "rb") as f:
    model = pickle.load(f)

# Load Alcohol Intake Label Encoder
with open("Alcohol_Inatke-lb.pkl", "rb") as f:
    alcohol_encoder = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")
@app.route("/prediction")
def prediction_page():
    return render_template("prediction.html")
@app.route("/methodology")
def methodology_page():
    return render_template("methodology.html")
@app.route("/about")
def about_page():
    return render_template("about.html")


@app.route("/predict", methods=["POST"])
def predict():

    Age = float(request.form["Age"])
    Gender = request.form["Gender"]
    Weight = float(request.form["Weight"])
    BMI = float(request.form["BMI"])

    Smoking = request.form["Smoking"]
    Alcohol_Intake = request.form["Alcohol_Intake"]
    Diet = request.form["Diet"]
    Stress_Level = request.form["Stress_Level"]

    Hypertension = int(request.form["Hypertension"])
    Diabetes = int(request.form["Diabetes"])
    Hyperlipidemia = int(request.form["Hyperlipidemia"])
    Previous_Heart_Attack = int(
        request.form["Previous_Heart_Attack"]
    )

    Systolic_BP = float(request.form["Systolic_BP"])
    Diastolic_BP = float(request.form["Diastolic_BP"])
    Heart_Rate = float(request.form["Heart_Rate"])
    Blood_Sugar_Fasting = float(
        request.form["Blood_Sugar_Fasting"]
    )
    Cholesterol_Total = float(
        request.form["Cholesterol_Total"]
    )


    # Gender encoding
    if Gender == "Female":
        Gender = 0
    elif Gender == "Male":
        Gender = 1
    else:
        Gender = 2


    # Smoking encoding
    if Smoking == "Never":
        Smoking = 0
    elif Smoking == "Current":
        Smoking = 1
    else:
        Smoking = 2


    # Alcohol Intake encoding
    Alcohol_Intake = alcohol_encoder.transform(
        [Alcohol_Intake]
    )[0]


    # Diet encoding
    if Diet == "Healthy":
        Diet = 0
    elif Diet == "Average":
        Diet = 1
    else:
        Diet = 2


    # Stress Level encoding
    if Stress_Level == "Low":
        Stress_Level = 0
    elif Stress_Level == "Medium":
        Stress_Level = 1
    else:
        Stress_Level = 2


    # Arrange input features in the same order as training
    input_data = [
        Age,
        Gender,
        Weight,
        BMI,
        Smoking,
        Alcohol_Intake,
        Diet,
        Stress_Level,
        Hypertension,
        Diabetes,
        Hyperlipidemia,
        Previous_Heart_Attack,
        Systolic_BP,
        Diastolic_BP,
        Heart_Rate,
        Blood_Sugar_Fasting,
        Cholesterol_Total
    ]


    # Make prediction
    prediction = model.predict([input_data])[0]


    # Display result
    if prediction == 1:
        result = "Heart Disease Detected"
    else:
        result = "No Heart Disease Detected"


    return render_template(
        "result.html",
        prediction=result
    )


if __name__ == "__main__":
    app.run(debug=True)