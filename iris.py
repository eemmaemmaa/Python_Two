import joblib
import tensorflow as tf

scaler = joblib.load("iris_scaler.joblib")  # from the notebook
iris_model = tf.keras.models.load_model("iris_model.h5")
target_names = ['setosa', 'versicolor', 'virginica']