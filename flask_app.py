from flask import Flask, render_template, request
import pandas as pd
from stock_calc import app_count
import student_performance
import cancer_prediction
import kickstarter
from attendance import model, mappings, cat_features
import json
import numpy as np
from iris import scaler, iris_model, target_names



app = Flask(__name__)

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/SLO2/')
def slo2():
    return render_template("SLO2.html")

@app.route("/calculate", methods=['POST'])
def calculate():
    high = float(request.form.get('todayHigh'))
    low = float(request.form.get('todayLow'))
    last = float(request.form.get('todayLast'))
    chg = float(request.form.get('todayChange'))
    tomorrow = app_count(last=last, high=high, low=low, chg=chg)
    return f"Estimated Last Tomorrow: {tomorrow}"

@app.route('/SLO3/')
def slo3():
    return render_template("SLO3.html")

@app.route("/student_performance", methods=['POST'])
def submit_new_profile():
    columns = ['study_hours_per_day', 'social_media_hours', 'netflix_hours', 'part_time_job', 'attendance_percentage',
               'sleep_hours', 'extracurricular_participation', 'gender_Female', 'gender_Male', 'gender_Other',
               'age_17', 'age_18', 'age_19', 'age_20', 'age_21', 'age_22', 'age_23', 'age_24']
    age = int(request.form.get('age'))
    study_hours = int(request.form.get('study_hours_per_day'))
    social_media = int(request.form.get('social_media_hours'))
    netflix_hours = int(request.form.get('netflix_hours'))
    job = 0 if request.form.get('par_time_job') is None else 1
    attendance = int(request.form.get('attendance_percentage'))
    sleep = int(request.form.get('sleep_hours'))
    extracurricular = 0 if request.form.get('extracurricular_participation') is None else 1
    gender = request.form.get('gender')

    age_17 = age_18 = age_19 = age_20 = age_21 = age_22 = age_23 = age_24 = 0
    if age == 17:
        age_17 = 1
    elif(age == 18):
        age_18 = 1
    elif (age == 19):
        age_19 = 1
    elif (age == 20):
        age_20 = 1
    elif(age == 21):
        age_21 = 1
    elif(age == 22):
        age_22 = 1
    elif(age == 23):
        age_23 = 1
    elif(age == 24):
        age_24 = 1

    gender_Male = gender_Female = gender_other = 0
    if(gender == "Male"):
        gender_Male = 1
    elif(gender == "Female"):
         gender_Female = 1
    elif(gender == "Other"):
        gender_other = 1

    
    dataframe = pd.DataFrame([[study_hours, social_media, netflix_hours,
                              job, attendance, sleep, extracurricular,
                              gender_Female, gender_Male, gender_other,
                              age_17, age_18, age_19, age_20, age_21, age_22,
                              age_23, age_24]], columns = columns)
    pass_fail = student_performance_model.predict(dataframe)
    if pass_fail == 0:
        pass_fail = "No"
    else:
        pass_fail = "Yes!"
        
    return f"Will you pass? {pass_fail}"


@app.route('/SLO4/')
def slo4():
    return render_template("SLO4.html")

@app.route("/submit_new_cancer_profile", methods=['POST'])
def submit_new_cancer_profile():
    columns = ['AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY', 'PEER_PRESSURE',
       'CHRONIC_DISEASE', 'FATIGUE', 'ALLERGY', 'WHEEZING',
       'ALCOHOL_CONSUMING', 'COUGHING', 'SHORTNESS_OF_BREATH',
       'SWALLOWING_DIFFICULTY', 'CHEST_PAIN', 'GENDER_F', 'GENDER_M']
    
    AGE = int(request.form.get('AGE'))
    SMOKING = 1 if request.form.get('SMOKING') is None else 2
    YELLOW_FINGERS = 1 if request.form.get('YELLOW_FINGERS') is None else 2
    ANXIETY = 1 if request.form.get('ANXIETY') is None else 2
    PEER_PRESSURE = 1 if request.form.get('PEER_PRESSURE') is None else 2
    CHRONIC_DISEASE = 1 if request.form.get('CHRONIC_DISEASE') is None else 2
    FATIGUE = 1 if request.form.get('FATIGUE') is None else 2
    ALLERGY = 1 if request.form.get('ALLERGY') is None else 2
    WHEEZING = 1 if request.form.get('WHEEZING') is None else 2
    ALCOHOL_CONSUMING = 1 if request.form.get('ALCOHOL_CONSUMING') is None else 2
    COUGHING = 1 if request.form.get('COUGHING') is None else 2
    SHORTNESS_OF_BREATH = 1 if request.form.get('SHORTNESS_OF_BREATH') is None else 2
    SWALLOWING_DIFFICULTY = 1 if request.form.get('SWALLOWING_DIFFICULTY') is None else 2
    CHEST_PAIN = 1 if request.form.get('CHEST_PAIN') is None else 2
    gender = request.form.get('gender')
    if gender == "GENDER_F":
        GENDER_F = 1
        GENDER_M = 0
    else:
        GENDER_F = 0
        GENDER_M = 1
    x_test_tmp = pd.DataFrame([[AGE, SMOKING, 
                                YELLOW_FINGERS, ANXIETY,
                                PEER_PRESSURE,
                                CHRONIC_DISEASE,
                                FATIGUE, ALLERGY, WHEEZING,
                                ALCOHOL_CONSUMING, COUGHING,
                                SHORTNESS_OF_BREATH, SWALLOWING_DIFFICULTY,
                                CHEST_PAIN, GENDER_F, GENDER_M]], columns = columns)

    preds = gbm_model.predict_proba(x_test_tmp)
    return f"Likelihood you have Lung Cancer: {preds[0][0]:.02%}%"


@app.route('/SLO5/')
def slo5():
    return render_template("SLO5.html")

@app.route("/kickstarter", methods=['POST'])
def alert():
    days_since_started = int(request.form.get('days_since_started'))
    percent_funded_threshold = int(request.form.get('percent_funded_threshold'))
    list_of_kickstarters = kickstarter.get_alert(days_since_started, percent_funded_threshold)

    return render_template("table.html", headings=list_of_kickstarters.columns, 
                           data=list_of_kickstarters.values)

@app.route('/SLO7/')
def slo7():
    return render_template("SLO7.html")

@app.route("/predict", methods=["POST"])
def predict_attendance():
    form_data = request.form.to_dict()

    encoded_data = list()
    for key in cat_features:
        encoded_data.append(mappings[key][form_data[key]])

    attendance_data_input = pd.DataFrame([encoded_data], columns=cat_features)

    pred = model.predict(attendance_data_input)
    pred_prob = model.predict_proba(attendance_data_input)
    result = "Present" if pred[0]==1 else "Absent"
    probability = pred_prob[0][pred[0]] * 100

    return render_template("predict.html", result=result, probability=round(probability,2))



with open("map_points.json") as f:
    accident_data = json.load(f)

@app.route("/SLO6")
def slo6():
    return render_template("SLO6.html")

@app.route("/map")
def data():
    return json.jsonify(accident_data)

@app.route("/SLO8", methods=["GET"])
def slo8():
    return render_template("SLO8.html")

@app.route("/iris", methods=["POST"])
def predict():
    try:
        sl = float(request.form['sepal_length'])
        sw = float(request.form['sepal_width'])
        pl = float(request.form['petal_length'])
        pw = float(request.form['petal_width'])
    except Exception as e:
        return render_template("iris_results.html", error="Invalid input: please enter numeric values.")

    sample = np.array([[sl, sw, pl, pw]])
    sample_scaled = scaler.transform(sample)
    probs = iris_model.predict(sample_scaled)[0]
    pred_idx = int(np.argmax(probs))
    pred_name = target_names[pred_idx]
    confidence = float(probs[pred_idx])

    prob_dict = {target_names[i]: float(round(probs[i], 4)) for i in range(len(probs))}
    return render_template("iris_results.html",
                           prediction=pred_name,
                           confidence=round(confidence, 4),
                           probs=prob_dict,
                           inputs={'sepal_length':sl,'sepal_width':sw,'petal_length':pl,'petal_width':pw})

    

gbm_model = cancer_prediction.startup()
student_performance_model = student_performance.startup()

if __name__ == "__main__":
    app.run()