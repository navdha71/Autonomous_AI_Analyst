# This file handles trainning the forecasting model
# It reads the data, prepares it into sequences for supervised learning
# Trains a Linear Regression model and saves the trained model to disk

import joblib
import os
import numpy as np 
from sklearn.linear_model import LinearRegression 
from src.data_loader import load_data
from src.config import WINDOW_SIZE , MODEL_PATH 

def create_sequences(data,window):

    # Convert the 1D array of data into sequences for trainning 
    X,y = [],[]                         # X is 'window' past days, y is the next day 
    for i in range(len(data)-window):
        X.append(data[i:i+window])      # Past 'window' days
        y.append(data[i+window])        # Target: next day 
    return np.array(X), np.array(y)


def train():
    df= load_data()                     # Load the CSV data

    # --- Handle missing values ---
    if df['data'].isnull().any():
        print("[train]found NaNs in csv files.filling with zero")
        df['data']= df['data'].fillna(0)

    data= df["data"].values                      # Get values as numpy array 
    X,y= create_sequences(data,WINDOW_SIZE)      # Create sequences for trainning

    OUTPUT_DIR = "data/processed"               
    os.makedirs(OUTPUT_DIR, exist_ok=True)   
                             # Create the directory if it does not exist
                             # exist_ok= True prevents error if the folder already exists

    np.save(os.path.join(OUTPUT_DIR, "X.npy"), X)  
                             # Save input sequences (features) as a numpy file
                             # X.npy will store all the past window input data for trainning

    np.save(os.path.join(OUTPUT_DIR, "y.npy"), y)
                             # Save target values (labels) as a numpy file
                             # y.npy will store the values the model needs to predict 

    print("[train] Sequences saved to", OUTPUT_DIR)
    
    # Check again for NaNs (Not a Number) in sequences and fix them 
    if np.isnan(X).any() or np.isnan(y).any():
     print("[train]found NaNs in sequences.replacing with zero")

    # Initialise and train Linear Regression model
    model= LinearRegression()
    model.fit(X,y)

    # Save the trained model to disk 
    joblib.dump(model, MODEL_PATH)
    print("model trained and save")

if __name__ == "__main__":
   train()                     # Train the model if the script is executed directly 
