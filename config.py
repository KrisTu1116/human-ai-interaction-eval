import os

# Configuration
# Set to False to run REAL API calls.
MOCK_MODE = False 

# Experiment Settings
NUM_ITERATIONS = 1 # 2 or 3 
USE_SECOND_JUDGE = True 


# Google AI Studio Key 
GOOGLE_API_KEY = ""

# DeepSeek API Key 

DEEPSEEK_API_KEY = ""

# Deleted both api keys for safety reasons

# -----------------------------------------------------

# Models to Evaluate
# Model A: DeepSeek R1 (The Reasoning Model)
MODEL_A_NAME = "deepseek-reasoner"
MODEL_A_PROVIDER = "deepseek"

# Model B: Google Gemini (High-end Model)
MODEL_B_NAME = "gemini-3-pro-preview" 
MODEL_B_PROVIDER = "google"

# Judges 
# Judge 1: Google Gemini 2.0 Flash
JUDGE_1_PROVIDER = "google"
JUDGE_1_MODEL = "gemini-2.0-flash"

# Judge 2: 
JUDGE_2_PROVIDER = "deepseek"
JUDGE_2_MODEL = "deepseek-chat"

# Files
RESULTS_FILE = "evaluation_results.json"
CHART_FILE = "comparison_chart.png"
