import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import pickle
import os

class DataProcessor:
    """Handle all data preprocessing and feature engineering"""
    
    def __init__(self):
        self.label_encoders = {}
        self.target_encodings = {}
        self.crop_season_encoder = None
        
    def load_data(self, file_path):
        """Load CSV data"""
        try:
            df = pd.read_csv(file_path)
            print(f"Dataset loaded successfully! Shape: {df.shape}")
            return df
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: '{file_path}' not found.")
    
    def verify_yield(self, df):
        """Verify and recalculate yield"""
        df = df.copy()
        df['Calculated_Yield'] = (df['Production'] / df['Area']).round(2)
        df['Target_Yield'] = df['Calculated_Yield']
        df = df.drop(['Yield', 'Calculated_Yield'], axis=1, errors='ignore')
        return df
    
    def target_encode(self, df, column, target='Target_Yield'):
        """Apply target encoding for high-cardinality features"""
        target_mean = df.groupby(column)[target].mean()
        df[f'{column}_target_encoded'] = df[column].map(target_mean)
        return df, target_mean
    
    def engineer_features(self, df):
        """Apply all feature engineering steps"""
        df = df.copy()
        
        # Target encoding for categorical features
        categorical_cols = ['State', 'District', 'Crop', 'Season']
        
        for col in categorical_cols:
            if col in df.columns:
                df, target_mean = self.target_encode(df, col)
                self.target_encodings[f'{col.lower()}_mean'] = target_mean
        
        # Create interaction feature: Crop_Season
        if 'Crop' in df.columns and 'Season' in df.columns:
            df['Crop_Season'] = df['Crop'] + '_' + df['Season']
            self.crop_season_encoder = LabelEncoder()
            df['Crop_Season_encoded'] = self.crop_season_encoder.fit_transform(df['Crop_Season'])
        
        return df
    
    def process_for_training(self, df):
        """Complete preprocessing pipeline for training"""
        # Verify yield
        df = self.verify_yield(df)
        
        # Check for missing values
        print("\nMissing values before processing:")
        print(df.isnull().sum())
        
        # Engineer features
        df = self.engineer_features(df)
        
        # Check skewness and apply log transformation if needed
        skewness = df['Target_Yield'].skew()
        print(f"\nSkewness of Target_Yield: {skewness:.4f}")
        
        if abs(skewness) > 1:
            df['Log_Target_Yield'] = np.log1p(df['Target_Yield'])
            print("Applied log transformation to Target_Yield")
        else:
            df['Log_Target_Yield'] = df['Target_Yield']
        
        # Drop original categorical columns
        columns_to_drop = ['State', 'District', 'Crop', 'Season', 'Crop_Season']
        df = df.drop(columns_to_drop, axis=1, errors='ignore')
        
        # Final check
        print("\nMissing values in final dataset:")
        print(df.isnull().sum())
        print(f"\nFinal dataset shape: {df.shape}")
        
        return df
    
    def save_encoders(self, save_dir='models_saved'):
        """Save all encoders and mappings"""
        os.makedirs(save_dir, exist_ok=True)
        
        # Save crop_season encoder
        if self.crop_season_encoder:
            with open(os.path.join(save_dir, 'crop_season_encoder.pkl'), 'wb') as f:
                pickle.dump(self.crop_season_encoder, f)
        
        # Save target encodings
        if self.target_encodings:
            with open(os.path.join(save_dir, 'target_encodings.pkl'), 'wb') as f:
                pickle.dump(self.target_encodings, f)
        
        print(f"\nEncoders saved to {save_dir}/")
    
    def load_encoders(self, save_dir='models_saved'):
        """Load saved encoders and mappings"""
        # Load crop_season encoder
        encoder_path = os.path.join(save_dir, 'crop_season_encoder.pkl')
        if os.path.exists(encoder_path):
            with open(encoder_path, 'rb') as f:
                self.crop_season_encoder = pickle.load(f)
        
        # Load target encodings
        encodings_path = os.path.join(save_dir, 'target_encodings.pkl')
        if os.path.exists(encodings_path):
            with open(encodings_path, 'rb') as f:
                self.target_encodings = pickle.load(f)
        
        print(f"Encoders loaded from {save_dir}/")
    
    def process_for_prediction(self, input_data):
        """Process single input for prediction"""
        df = pd.DataFrame([input_data])
        
        # Apply target encodings
        for key, encoding_map in self.target_encodings.items():
            col = key.replace('_mean', '').capitalize()
            if col in df.columns:
                df[f'{col}_target_encoded'] = df[col].map(encoding_map).fillna(encoding_map.mean())
        
        # Create and encode Crop_Season
        if 'Crop' in df.columns and 'Season' in df.columns:
            df['Crop_Season'] = df['Crop'] + '_' + df['Season']
            if self.crop_season_encoder:
                df['Crop_Season_encoded'] = self.crop_season_encoder.transform(df['Crop_Season'])
        
        # Drop categorical columns
        columns_to_drop = ['State', 'District', 'Crop', 'Season', 'Crop_Season']
        df = df.drop(columns_to_drop, axis=1, errors='ignore')
        
        return df
