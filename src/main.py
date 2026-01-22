# This is the entry point of the autonomous AI analyst project 
# It loads the data, loads the train model and starts the continuous autonomous loop
 
import joblib
from src.data_loader import load_data
from src.config import MODEL_PATH, WINDOW_SIZE, REPORT_PATH
from src.autonomous_loop import run_autonomous_analysis

def main():
    print("Loading data...")
    df= load_data()                 # Load and prepare the data

    print("Loading model...")
    model= joblib.load(MODEL_PATH)  # Load the trained forecasting model

    print("Running Autonomous AI Analyst")

    # Start the continuous autonomous analysis loop 
    # This loop will monitor CSV changes, retrain the model if needed 
    # Run the agents and save the updated reports 
    run_autonomous_analysis(df, model, WINDOW_SIZE, continuous=True, report_path= REPORT_PATH)

if __name__ == "__main__" :
    main()                         # Run the main function when this script is executed 
