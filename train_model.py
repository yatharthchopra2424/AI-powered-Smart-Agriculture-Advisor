"""
Training script for crop yield prediction model
Run this script to train the model on your dataset
"""

import sys
import os

# Add src to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.data.data_processor import DataProcessor
from src.models.model_trainer import ModelTrainer
import pandas as pd

def main():
    print("="*60)
    print("CROP YIELD PREDICTION - MODEL TRAINING")
    print("="*60)
    
    # Update this path to your CSV file
    data_path = 'cleaned_data.csv'
    
    if not os.path.exists(data_path):
        print(f"\nError: Data file not found at {data_path}")
        print("Please update the 'data_path' variable in train_model.py")
        return
    
    # Initialize data processor
    print("\n[1/5] Initializing Data Processor...")
    processor = DataProcessor()
    
    # Load and process data
    print("\n[2/5] Loading and processing data...")
    df = processor.load_data(data_path)
    processed_df = processor.process_for_training(df)
    
    # Save processed data
    processed_df.to_csv('processed_data_for_training.csv', index=False)
    print("Processed data saved as 'processed_data_for_training.csv'")
    
    # Save encoders
    print("\n[3/5] Saving encoders...")
    processor.save_encoders()
    
    # Train model
    print("\n[4/5] Training model...")
    trainer = ModelTrainer(model_type='random_forest')
    metrics = trainer.train(processed_df)
    
    # Get feature importance
    print("\n[5/5] Analyzing feature importance...")
    importance_df = trainer.get_feature_importance(top_n=15)
    importance_df.to_csv('feature_importance.csv', index=False)
    
    # Save model
    trainer.save_model()
    
    print("\n" + "="*60)
    print("TRAINING COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nSaved files:")
    print("  - models_saved/crop_yield_model.pkl")
    print("  - models_saved/crop_season_encoder.pkl")
    print("  - models_saved/target_encodings.pkl")
    print("  - processed_data_for_training.csv")
    print("  - feature_importance.csv")
    print("\nYou can now run the Streamlit app!")

if __name__ == "__main__":
    main()
