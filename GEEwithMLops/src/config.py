"""
Configuration file for the water quality prediction pipeline
"""
import os
from dotenv import load_dotenv


# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
RAW_DATA_DIR = os.path.join(DATA_DIR, 'raw')
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, 'processed')
MODELS_DIR = os.path.join(BASE_DIR, 'models', 'trained_models')
ENV_PATH = os.path.join(BASE_DIR, '.env')
load_dotenv(dotenv_path=ENV_PATH)

GEE_PROJECT_ID = os.getenv("GEE_PROJECT_ID", "ee-singhparth427")
GEE_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS") or os.getenv("GEE_CREDENTIALS") or "src/nadinetra-ee-key.json"

# Create directories if they don't exist
for directory in [RAW_DATA_DIR, PROCESSED_DATA_DIR, MODELS_DIR]:
    os.makedirs(directory, exist_ok=True)

# GEE Configuration
LAKE_COORDS = [
 [77.1060, 28.7035],
      [77.1130, 28.7035],
      [77.1130, 28.7090],
      [77.1060, 28.7090],
      [77.1060, 28.7035]

]

SENTINEL_COLLECTION = 'COPERNICUS/S2_SR'
BANDS = ['B2', 'B3', 'B4', 'B8']
SCALE = 10
MAX_CLOUD_COVER = 80

# Target parameters
TARGET_PARAMS = ['TSS', 'Turbidity', 'Chlorophyll']

# Model parameters (to be loaded from params.yaml)
RANDOM_STATE = 42
TEST_SIZE = 0.2
