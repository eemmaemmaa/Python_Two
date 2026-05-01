import pickle
import pandas as pd

def startup():
    gbm_model = pickle.load(open('gbm_model_dump.p', "rb"))
    return gbm_model

gbm_model = startup()

columns = ['AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY', 'PEER_PRESSURE',
       'CHRONIC_DISEASE', 'FATIGUE', 'ALLERGY', 'WHEEZING',
       'ALCOHOL_CONSUMING', 'COUGHING', 'SHORTNESS_OF_BREATH',
       'SWALLOWING_DIFFICULTY', 'CHEST_PAIN', 'GENDER_F', 'GENDER_M']

AGE = 55
SMOKING = 2
YELLOW_FINGERS = 1
ANXIETY = 2
PEER_PRESSURE = 1
CHRONIC_DISEASE = 1
FATIGUE = 2
ALLERGY = 1
WHEEZING = 2
ALCOHOL_CONSUMMINNG = 1
COUGHING = 1
SHORTNESS_OF_BREATH = 1
SWALLOWING_DIFFICULTY = 2
CHEST_PAIN = 1
GENDER_F = 0
GENDER_M = 1

if __name__ == '__main__':
    x_test = pd.DataFrame([[AGE, SMOKING, 
                                YELLOW_FINGERS, ANXIETY,
                                PEER_PRESSURE,
                                CHRONIC_DISEASE,
                                FATIGUE, ALLERGY, WHEEZING,
                                ALCOHOL_CONSUMMINNG, COUGHING,
                                SHORTNESS_OF_BREATH, SWALLOWING_DIFFICULTY,
                                CHEST_PAIN, GENDER_F, GENDER_M]], columns = columns)

    preds = gbm_model.predict_proba(x_test)
    print(f"Likelihood you have Lung Cancer: {preds[0][0]*100: .02%}: %")