# This file defines a function to load the data CSV 
# Convert the date column to proper date-time format
# And sort the data by date for analysis 

import pandas as pd 
from src.config import DATA_PATH
def load_data():
    df=  pd.read_csv(DATA_PATH)              # Read the CSV file into a pandas data frame 
    df['date']= pd.to_datetime(df['date'])   # Convert date column to date-time objects 
    df= df.sort_values('date')               # Sort the data frame by date in ascending order
    return df 
