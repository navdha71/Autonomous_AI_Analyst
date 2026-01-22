# This file runs the main automonous AI loop that continuously watches data changes
# It retrain the model if needed analyze results using agents
# It generates updated reports automatically

import os 
import time
import joblib
from src.data_loader import load_data
from src.train_model import train
from src.agents.planner_agent import plan_tasks
from src.agents.analyst_agent import perform_analysis
from src.agents.reporter_agent import generate_report
from src.config import DATA_PATH, WINDOW_SIZE, REPORT_PATH, MODEL_PATH

CHECK_INTERVAL=10                             # Seconds between loop iterations 

def run_autonomous_analysis(df, model, window_size, continuous=True, report_path= REPORT_PATH):
    last_csv_mod_time= os.path.getmtime(DATA_PATH)
    
    while True:        
        # --- Check if CSV change ---
        current_mod_time= os.path.getmtime(DATA_PATH)
        if current_mod_time!= last_csv_mod_time:
            print("[Autonomous Loop] CSV changed. retrainning model")
            train()                            # Retrain model on updated CSV

            model= joblib.load(MODEL_PATH)     # Reload trained model 
            df= load_data()                    # Reload updated CSV
            last_csv_mod_time= current_mod_time

        # --- Planner: define tasks ---
        tasks= plan_tasks()
        print(f"[Planner] Tasks: {tasks}")    

        # --- Analyst: compute stats and forecast ---
        stats, forecasted= perform_analysis(df, model, window_size)
        print(f"[Analyst] Stats computed, Forecast generated")

        # --- Reporter: generate report ---
        report= generate_report(stats, forecasted)
        with open(report_path, "w") as f:
            f.write(report)
        print(f"[Reporter] Report generated. Saved to {report_path}")

        if not continuous:
            break

        time.sleep(CHECK_INTERVAL)

        

