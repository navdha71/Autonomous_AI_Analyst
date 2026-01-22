# This agent handles the planner role in autonomous system 
# It decides what task need to be done by analyst agent

def plan_tasks():
    # Define a simple set of tasks for the analyst to perform 
    tasks= [
        "Analyse data statistics",
        "Forecaste next 7 days",
        "Check for anomalies"     # Identify unusual patterns or risks   
    ]

    return tasks