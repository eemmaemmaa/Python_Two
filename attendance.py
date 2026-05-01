import pickle

model = pickle.load(open("model/nb_model.pkl", "rb"))
le_dict = pickle.load(open("model/label_encoders.pkl","rb"))

mappings = {
    "age_bin": {'16-18':0, '19-20':1, '21-22':2, '23-24':3, '25-26':4},
    "course": {'pharmacy':0, 'b.sc':1, 'b.tech':2, 'bca':3, 'nursing':4, 'b.com':5, 'diploma':6},
    "year": {'1st year':0, '2nd year':1, '3rd year':2, '4th year':3},
    "internet_access": {'yes':1, 'no':0},
    "hostel_resident": {'yes':1, 'no':0},
    "class_type": {'online':0, 'offline':1},
    "weather": {'sunny':0, 'cloudy':1, 'rainy':2, 'hot':3},
    "study_hours_bin": {'0-2':0, '2-4':1, '4-6':2, '6-8':3, '8-10':4},
    "sleep_hours_bin": {'0-4':0, '4-6':1, '6-8':2, '8-10':3, '10-12':4},
    "travel_time_bin": {'0-15':0, '15-30':1, '30-45':2, '45-60':3, '60+':4}
}

cat_features = [
    'age_bin', 'course', 'year',
    'internet_access', 'hostel_resident', 'class_type', 'weather',
    'study_hours_bin', 'sleep_hours_bin', 'travel_time_bin'
]