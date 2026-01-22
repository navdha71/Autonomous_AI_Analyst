from typing import List 
def call_llm(forecasted:List[float]) -> str:
    
    # --- SAFETY CHECK: make sure we have enough data ---
    if not forecasted or len(forecasted) < 2 :
        trend = "stable data"                # Not enough info to detect trend 
    else :
        start_value = float(forecasted[0])   # First forecasted day 
        end_value = float(forecasted[-1])    # Last forecasted day

        # Decide the trend 
        if end_value > start_value :
            trend = "increasing data"
        elif end_value < start_value :
            trend = "decreasing data"
        else: 
            trend = "stable data"

    # --- CREATE A SIMPLE REPORT ---
    report = (
        "[MOCK GPT RESPONSE] \n" 
        "Analysis : \n" 
        f"Trend : {trend} \n"
        "Recommendation 1 : adjust the inventry based on trend \n"
        f"Recommendation 2 : your sale is {trend}, launch promotional campaign \n" 
    )

    return report   # Return the generated report as text
