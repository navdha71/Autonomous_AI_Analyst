# This agent handles the analyst role in autonomous system 
# It compute statistics from the data and generates a forecast for future days 

from src.analyzer import analyse_data     # Function to compute min, max, mean, std, etc
from src.forecaster import forecast       # Function to forecast next seven days 

def perform_analysis(df, model, window_size): 
                                        # df: pandas data frame with data
                                        # model: trained forecasting model
                                        # window_size: no of past days to use for prediction

    stats= analyse_data(df)          # Compute stats like min, max, mean, std, etc     
    forecasted= forecast(df, model, window_size) 
                                     # Forecast data for next few days using the model
    
    return stats, forecasted   
