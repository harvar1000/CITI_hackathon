import os
import numpy as np
import pandas as pd
import joblib
## Load the model 
# Load the model from the pickle file
with open('random_forest_model.pkl', 'rb') as file:
    model = joblib.load(file)


X_val=pd.read_csv("input_value_v2.csv")
X=np.array(X_val)
if __name__=="__main__":

        # Make predictions
        y_pred = model.predict(X)
        print(y_pred)