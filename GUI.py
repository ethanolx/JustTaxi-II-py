import pickle
import tkinter as tk
from tkinter.filedialog import askopenfile
import pandas as pd
from typing import List
import dill
from sklearn.pipeline import Pipeline
from sklearn.linear_model import RidgeClassifier
import sklearn.utils._typedefs
from sklearn.decomposition import PCA
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.base import BaseEstimator, TransformerMixin


class FeatureEngineer(BaseEstimator, TransformerMixin):
    def __init__(self) -> None:
        super().__init__()

    def fit(self, X=None, y=None):
        return self

    def transform(self, X):
        X_copy = X.copy()
        for col in ['mean_speed', 'max_speed']:
            X_copy[col] /= 3.6
        for col in ['max_second']:
            X_copy[col] *= 60.0
        return X_copy.set_index(keys='BookingID')


with open('models/pipeline.pkl', 'rb') as pipeline_bin:
    model = dill.load(pipeline_bin)

with open('models/columns.pkl', 'rb') as model_columns:
    columns = pickle.load(model_columns)

col_labels = {
    'BookingID': 'BookingID',
    'mean_accel_x': 'Mean Acceleration-X (m/s2)',
    'mean_accel_y': 'Mean Acceleration-Y (m/s2)',
    'mean_accel_z': 'Mean Acceleration-Z (m/s2)',
    'mean_gyro_x': 'Mean Gyro-X (rad/s)',
    'mean_gyro_y': 'Mean Gyro-Y (rad/s)',
    'mean_gyro_z': 'Mean Gyro-Z (rad/s)',
    'mean_speed': 'Mean Speed (km/h)',
    'min_accel_x': 'Minimum Acceleration-X (m/s2)',
    'min_accel_y': 'Minimum Acceleration-Y (m/s2)',
    'min_accel_z': 'Minimum Acceleration-Z (m/s2)',
    'min_gyro_x': 'Minimum Gyro-X (rad/s)',
    'min_gyro_y': 'Minimum Gyro-Y (rad/s)',
    'min_gyro_z': 'Minimum Gyro-Z (rad/s)',
    'max_accel_x': 'Maximum Acceleration-X (m/s2)',
    'max_accel_y': 'Maximum Acceleration-Y (m/s2)',
    'max_accel_z': 'Maximum Acceleration-Z (m/s2)',
    'max_gyro_x': 'Maximum Gyro-X (rad/s)',
    'max_gyro_y': 'Maximum Gyro-Y (rad/s)',
    'max_gyro_z': 'Maximum Gyro-Z (rad/s)',
    'max_second': 'Maximum Trip Duration (mins)',
    'max_speed': 'Maximum Speed (km/h)',
    'mean_accel_x_change': 'Mean Acceleration-X Change (m/s3)',
    'mean_accel_y_change': 'Mean Acceleration-Y Change (m/s3)',
    'mean_accel_z_change': 'Mean Acceleration-Z Change (m/s3)',
    'mean_gyro_x_change': 'Mean Gyro-X Change (rad/s3)',
    'mean_gyro_y_change': 'Mean Gyro-Y Change (rad/s3)',
    'mean_gyro_z_change': 'Mean Gyro-Z Change (rad/s3)',
    'mean_speed_change': 'Mean Speed Change (m/s2)',
    'max_accel_x_change': 'Maximum Acceleration-X Change (m/s3)',
    'max_accel_y_change': 'Maximum Acceleration-Y Change (m/s3)',
    'max_accel_z_change': 'Maximum Acceleration-Z Change (m/s3)',
    'max_gyro_x_change': 'Maximum Gyro-X Change (rad/s3)',
    'max_gyro_y_change': 'Maximum Gyro-Y Change (rad/s3)',
    'max_gyro_z_change': 'Maximum Gyro-Z Change (rad/s3)',
    'max_speed_change': 'Maximum Speed Change (m/s2)'
}

col_labels_reversed = {v: k for k, v in col_labels.items()}


def view(root: tk.Tk):
    input_elements: List[tk.Entry] = []

    # root.columnconfigure(0, weight=1)

    for i, col_name in enumerate(columns):
        row = i // 2
        col = (i % 2) * 2

        label_el = tk.Label(text=col_labels[col_name])
        label_el.grid(row=row, column=col, sticky=tk.W)

        input_el = tk.Entry()
        input_el.grid(row=row, column=col + 1, sticky=tk.W)

        input_elements.append(input_el)

    label_Prediction = tk.Label(text='No Prediction Yet')
    label_Prediction.grid(row=18, column=3, sticky=tk.W)

    def predict():
        df = pd.DataFrame(data=[[float(e.get()) for e in input_elements]],
                          columns=columns)
        prediction = model.predict(df)[0]
        definitions = ['Safe', 'Dangerous']
        label_Prediction['text'] = definitions[prediction]
        label_Prediction['fg'] = 'red' if prediction == 1 else 'green'

    predict_button = tk.Button(text='Predict', command=predict, bg='green')
    predict_button.grid(row=18, column=2, sticky=tk.W)

    def open_file():
        csv_contents = askopenfile(mode='r', filetypes=[('Batch Files', '*.csv')])
        if csv_contents is not None:
            df = pd.read_csv(csv_contents, header=0)
            df.rename(mapper=col_labels_reversed, axis=1, inplace=True)  # type: ignore
            df['Prediction'] = model.predict(df)  # type: ignore
            df.rename(mapper=col_labels, axis=1, inplace=True)  # type: ignore
            df.to_csv(csv_contents.name[:-4] + '-predictions.csv', index=False)  # type: ignore

    upload_button = tk.Button(
        text='Choose File ',
        command=open_file
    )
    upload_button.grid(row=19, column=0, sticky=tk.W)


if __name__ == "__main__":
    root = tk.Tk()
    view(root=root)
    root.title('JustTaxi Prediction GUI')
    root.wm_geometry("800x450")
    root.mainloop()
