def analyse_data(df) :                # Take only the data column from the data frame 
                        
    data= df["data"].values           # Dot(.) values converts it into a numpy array 
    return {
        "mean": float(data.mean()) ,  # Average data value 
        "min" : float(data.min()) ,   # Lowest data value
        "max" : float(data.max()) ,   # Highest data value
        "std" : float(data.std()) ,   # Standard deviation: shows how much data vary 
        "data" : data.tolist()       
             # It converts numpy array to a normal python list 
             # Because numpy array can not be directly converted to JSON (for saving results)
    }