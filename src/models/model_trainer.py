import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import pickle
import os

class ModelTrainer:
    """Handle model training and evaluation"""
    
    def __init__(self, model_type='random_forest'):
        self.model_type = model_type
        self.model = None
        self.feature_names = None
        self.use_log_target = False
        
    def initialize_model(self):
        """Initialize the ML model"""
        if self.model_type == 'random_forest':
            self.model = RandomForestRegressor(
                n_estimators=200,
                max_depth=20,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            )
        elif self.model_type == 'gradient_boosting':
            self.model = GradientBoostingRegressor(
                n_estimators=200,
                max_depth=10,
                learning_rate=0.1,
                random_state=42
            )
        else:
            raise ValueError(f"Unknown model type: {self.model_type}")
    
    def prepare_data(self, df):
        """Prepare features and target"""
        # Determine which target to use
        if 'Log_Target_Yield' in df.columns:
            skewness = df['Target_Yield'].skew() if 'Target_Yield' in df.columns else 2
            if abs(skewness) > 1:
                y = df['Log_Target_Yield']
                self.use_log_target = True
                print("Using Log_Target_Yield as target")
            else:
                y = df['Target_Yield']
                print("Using Target_Yield as target")
        else:
            y = df['Target_Yield']
        
        # Features
        X = df.drop(['Target_Yield', 'Log_Target_Yield'], axis=1, errors='ignore')
        self.feature_names = X.columns.tolist()
        
        return X, y
    
    def train(self, df, test_size=0.2):
        """Train the model"""
        # Prepare data
        X, y = self.prepare_data(df)
        
        # Train-test split
        stratify_col = df['Crop_Year'] if 'Crop_Year' in df.columns else None
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=test_size, 
            random_state=42,
            stratify=stratify_col
        )
        
        print(f"\nTraining set shape: {X_train.shape}")
        print(f"Test set shape: {X_test.shape}")
        
        # Initialize and train model
        self.initialize_model()
        print(f"\nTraining {self.model_type} model...")
        self.model.fit(X_train, y_train)
        
        # Evaluate
        metrics = self.evaluate(X_test, y_test)
        
        # Cross-validation
        cv_scores = cross_val_score(
            self.model, X_train, y_train, 
            cv=5, 
            scoring='neg_mean_squared_error'
        )
        print(f"\nCross-validation RMSE: {np.sqrt(-cv_scores.mean()):.4f} (+/- {np.sqrt(cv_scores.std()):.4f})")
        
        return metrics
    
    def evaluate(self, X_test, y_test):
        """Evaluate model performance"""
        y_pred = self.model.predict(X_test)
        
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)
        
        print("\n" + "="*50)
        print("MODEL EVALUATION METRICS")
        print("="*50)
        print(f"RMSE: {rmse:.4f}")
        print(f"R² Score: {r2:.4f}")
        print(f"MAE: {mae:.4f}")
        print("="*50)
        
        return {
            'rmse': rmse,
            'r2': r2,
            'mae': mae
        }
    
    def get_feature_importance(self, top_n=10):
        """Get feature importance"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        importance_df = pd.DataFrame({
            'Feature': self.feature_names,
            'Importance': self.model.feature_importances_
        }).sort_values('Importance', ascending=False)
        
        print(f"\nTop {top_n} Important Features:")
        print(importance_df.head(top_n))
        
        return importance_df
    
    def predict(self, X):
        """Make predictions"""
        if self.model is None:
            raise ValueError("Model not trained yet!")
        
        predictions = self.model.predict(X)
        
        # Reverse log transformation if needed
        if self.use_log_target:
            predictions = np.expm1(predictions)
        
        return predictions
    
    def save_model(self, save_dir='models_saved', model_name='crop_yield_model.pkl'):
        """Save trained model"""
        os.makedirs(save_dir, exist_ok=True)
        
        model_path = os.path.join(save_dir, model_name)
        model_data = {
            'model': self.model,
            'feature_names': self.feature_names,
            'use_log_target': self.use_log_target,
            'model_type': self.model_type
        }
        
        with open(model_path, 'wb') as f:
            pickle.dump(model_data, f)
        
        print(f"\nModel saved to {model_path}")
    
    def load_model(self, save_dir='models_saved', model_name='crop_yield_model.pkl'):
        """Load trained model"""
        model_path = os.path.join(save_dir, model_name)
        
        with open(model_path, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.feature_names = model_data['feature_names']
        self.use_log_target = model_data['use_log_target']
        self.model_type = model_data['model_type']
        
        print(f"Model loaded from {model_path}")
