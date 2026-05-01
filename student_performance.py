import pandas as pd
import numpy as np
import matplotlib.pyplot as plt; plt.rcdefaults()

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.feature_selection import RFE

def startup():
        student_data = pd.read_csv("student_habits_performance.csv")

        student_data['parental_education_level'] = student_data['parental_education_level'].replace(np.nan, 'Unknown')

        columns_to_drop = ['diet_quality', 'exercise_frequency', 'parental_education_level', 'internet_quality', 
                        'mental_health_rating', 'student_id']
        columns_to_keep = [f for f in list(student_data) if f not in columns_to_drop]
        student_data = student_data[columns_to_keep]

        student_data['passed'] = np.where(student_data['exam_score']>69.9, 1, 0)
        student_data['part_time_job'] = np.where(student_data['part_time_job'] == 'Yes', 1, 0)
        student_data['extracurricular_participation'] = np.where(student_data['extracurricular_participation'] == 'Yes', 1, 0)

        def prepare_data_for_model(raw_dataframe, target_columns, drop_first = False, make_na_col = False):
                student_dummy = pd.get_dummies(raw_dataframe, columns = target_columns,
                                        drop_first=drop_first,
                                        dummy_na=make_na_col)
                return (student_dummy)

        target_columns=['gender', 'age']
        student_data_ready = prepare_data_for_model(student_data, target_columns)

        features = [feat for feat in list(student_data_ready) if feat not in ['exam_score', 'passed']]
        X_train, X_test, y_train, y_test = train_test_split(student_data_ready[features],
                                                        student_data_ready['passed'],
                                                        test_size=0.3,
                                                        random_state=42)

        lr_model = LogisticRegression()
        lr_model.fit(X_train, y_train.values.ravel())
        return lr_model
        #y_pred = lr_model.predict(X_test)
