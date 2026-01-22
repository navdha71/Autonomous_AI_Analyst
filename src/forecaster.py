# This file defines a function to forecast the next 7 days of data 
# Using a trained model and the last few days of actual data

import numpy as np
def forecast(df, model, window_size):
    data = df['data'].values        # Take the data column values as a numpy array
                                    # Use actual data not model 
    X_pred = []
    last_window = data[-window_size :]  
                                   # Get the last 'window_size' points to start forecasting
    window = last_window.copy()    # Copy so we don't modify original data 
    forecasted = []                # List to store forecasted data

    for _ in range(7) :                    # For next 7 days 
        X_input = np.array(window).reshape(1,-1) 
                                           # Prepare input for the model(reshape to 2D array)
        y_pred = model.predict(X_input)[0] # Predict the next day's data 
        forecasted.append(y_pred)          # Add prediction to the list 

        # Update the window: remove oldest value, add new prediction 
        window = np.roll(window, -1)       # Shift values left
        window[-1] = y_pred                # Replace last value with predicted one
    
    return forecasted 
