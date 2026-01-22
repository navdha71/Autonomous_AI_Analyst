# This agent handles the reporter role in autonomous system 
# It generates a human readable report based on the data 

from src.llm_client import call_llm  # Function to simulate AI generated report 

def generate_report(stats, forecasted):
    data_values= stats["data"]      # Get the original data values from the stats dictionary
    report= call_llm(data_values)  
       # Call the LLM client to generate a report
       # We intentionally ignore forecasted values here to avoid incorrect trend analysis

    return report 
 