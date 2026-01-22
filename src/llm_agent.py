# This file defines a function to generate natural language insights
# From statistics and forecasted data using an AI (LLM) client

from src.llm_client import call_llm
def generate_insights(stats,forecast) :    

    # Prepare a prompt (instructions) for the AI 
    # Includes stats, forecast and clear tasks for AI to do 
    prompt = f"""
you are an autonomous AI data analyst
  
STATISTICS :
- Mean data : {stats['mean']}
- Min data : {stats['min']}
- Max data : {stats['max']}
- Std deviation : {stats['std']}
- Trend : {stats['trend']}

FORECAST(next days) : 
{forecast}

TASKS : 
1 Interpret the trend and forecast
2 Identify risks and anomalies
3 Give 2 actionable business recommendations 
4 Write in a professional report style 
"""
    return call_llm (prompt)    # Send the prompt to the LLM and return AI generated report
