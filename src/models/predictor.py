import pandas as pd
import numpy as np
import pickle
import os

class YieldPredictor:
    """Handle predictions using trained model"""
    
    def __init__(self, model_dir='models_saved'):
        self.model_dir = model_dir
        self.model = None
        self.data_processor = None
        self.feature_names = None
        
    def load_model(self, model_name='crop_yield_model.pkl'):
        """Load the trained model"""
        model_path = os.path.join(self.model_dir, model_name)
        
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.feature_names = model_data['feature_names']
        self.use_log_target = model_data.get('use_log_target', False)
        
        print(f"Model loaded successfully from {model_path}")
    
    def load_data_processor(self):
        """Load the data processor with encoders"""
        from src.data.data_processor import DataProcessor
        
        self.data_processor = DataProcessor()
        self.data_processor.load_encoders(self.model_dir)
        
        print("Data processor loaded successfully")
    
    def predict_single(self, input_data):
        """
        Predict yield for a single input
        
        Args:
            input_data (dict): Dictionary with keys:
                - State
                - District
                - Crop
                - Season
                - Crop_Year
                - Area
                - Production
        
        Returns:
            float: Predicted yield
        """
        if self.model is None:
            self.load_model()
        
        if self.data_processor is None:
            self.load_data_processor()
        
        # Process input
        processed_df = self.data_processor.process_for_prediction(input_data)
        
        # Ensure correct feature order
        processed_df = processed_df[self.feature_names]
        
        # Predict
        prediction = self.model.predict(processed_df)[0]
        
        # Reverse log transformation if needed
        if self.use_log_target:
            prediction = np.expm1(prediction)
        
        return prediction
    
    def predict_batch(self, input_df):
        """
        Predict yield for multiple inputs
        
        Args:
            input_df (pd.DataFrame): DataFrame with required columns
        
        Returns:
            np.array: Predicted yields
        """
        if self.model is None:
            self.load_model()
        
        if self.data_processor is None:
            self.load_data_processor()
        
        predictions = []
        
        for _, row in input_df.iterrows():
            input_data = row.to_dict()
            pred = self.predict_single(input_data)
            predictions.append(pred)
        
        return np.array(predictions)
    
    def get_feature_importance(self):
        """Get feature importance from the model"""
        if self.model is None:
            self.load_model()
        
        importance_df = pd.DataFrame({
            'Feature': self.feature_names,
            'Importance': self.model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        return importance_df
