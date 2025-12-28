# 🚀 QUICK START GUIDE - AgriPredict AI

## 📋 Prerequisites Checklist

Before starting, ensure you have:
- ✅ Python 3.8+ installed
- ✅ pip package manager
- ✅ Your `cleaned_data.csv` file

## 🎯 Step-by-Step Setup

### Step 1: Prepare Your Data

Place your `cleaned_data.csv` file in the project root:
```
c:\Users\yatha\OneDrive\Desktop\good hackathon\cleaned_data.csv
```

**Required columns in CSV:**
- State
- District
- Crop
- Season
- Crop_Year
- Area
- Production
- Yield

### Step 2: Install Dependencies

Open PowerShell/Terminal in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install:
- pandas, numpy (data processing)
- scikit-learn (machine learning)
- streamlit (web framework)
- plotly (visualizations)
- matplotlib, seaborn (charts)

### Step 3: Train the Model

Run the training script:

```bash
python train_model.py
```

**What happens:**
1. Loads your CSV data
2. Performs data preprocessing and feature engineering
3. Trains Random Forest model (takes 1-2 minutes)
4. Saves model to `models_saved/` folder
5. Generates feature importance analysis

**Output files created:**
- `models_saved/crop_yield_model.pkl` - Trained ML model
- `models_saved/crop_season_encoder.pkl` - Encoders for categorical data
- `models_saved/target_encodings.pkl` - Target encoding mappings
- `processed_data_for_training.csv` - Processed dataset
- `feature_importance.csv` - Feature analysis

### Step 4: Launch the App

Start the Streamlit application:

```bash
streamlit run app.py
```

**Or use the quick launcher:**
- Windows: Double-click `run.bat`
- Linux/Mac: `./run.sh`

The app will open in your browser at: `http://localhost:8501`

## 🎨 Using the Application

### Home Page
- Overview of the system
- Key statistics and features
- Getting started information

### Predict Page
1. Select your location (State, District)
2. Choose crop type and season
3. Enter cultivation year
4. Input area (hectares) and production (tonnes)
5. Click "🔮 Predict Yield"
6. Get instant results with recommendations

### Analytics Page
- View model performance metrics
- Explore feature importance
- Analyze crop distribution
- See yield trends over years

### About Page
- Learn about the technology
- Understand the model
- View project details

## 🐛 Troubleshooting

### Issue: "Model not found" error
**Solution:** Run `python train_model.py` first

### Issue: "cleaned_data.csv not found"
**Solution:** Place your CSV file in the project root directory

### Issue: Import errors
**Solution:** Install dependencies: `pip install -r requirements.txt`

### Issue: CSS not loading
**Solution:** Ensure `frontend/styles/main.css` exists

### Issue: Port already in use
**Solution:** Run with different port: `streamlit run app.py --server.port 8502`

## 🎓 Tips for Best Results

### Data Quality
- Ensure your CSV has no missing values
- Remove outliers if present
- Use consistent naming for states/districts

### Model Training
- More data = better predictions
- Include diverse crop types
- Cover multiple years and seasons

### Making Predictions
- Use realistic values for area and production
- Select appropriate season for your crop
- Choose correct state/district for accuracy

## 📊 Expected Performance

With good quality data (10,000+ records):
- **Accuracy:** 95%+ R² score
- **Training Time:** 1-2 minutes
- **Prediction Time:** < 1 second
- **Model Size:** ~5-10 MB

## 🔄 Retraining the Model

To retrain with updated data:

1. Update `cleaned_data.csv` with new records
2. Run: `python train_model.py`
3. Model will be automatically updated
4. Restart the app to use new model

## 💡 Advanced Usage

### Custom Model Parameters

Edit `src/models/model_trainer.py` to tune hyperparameters:

```python
self.model = RandomForestRegressor(
    n_estimators=200,      # More trees = better accuracy (slower)
    max_depth=20,          # Deeper trees = more complex patterns
    min_samples_split=5,   # Minimum samples to split a node
    random_state=42,
    n_jobs=-1              # Use all CPU cores
)
```

### Switching to Gradient Boosting

In `train_model.py`, change:
```python
trainer = ModelTrainer(model_type='gradient_boosting')
```

### Adding Custom Features

Edit `src/data/data_processor.py` in the `engineer_features()` method:
```python
# Example: Add rainfall data
df['rainfall_impact'] = df['Rainfall'] * df['Area']
```

## 📱 Deployment Options

### Local Network Access
```bash
streamlit run app.py --server.address 0.0.0.0
```
Access from other devices: `http://YOUR_IP:8501`

### Cloud Deployment
- **Streamlit Cloud:** Free hosting for Streamlit apps
- **Heroku:** Deploy with `Procfile`
- **AWS/Azure:** Use Docker container

## 🔐 Data Privacy

- All processing happens locally
- No data is sent to external servers
- Models are stored on your machine
- You control your data completely

## 📞 Need Help?

If you encounter issues:
1. Check the Troubleshooting section above
2. Review the error messages carefully
3. Ensure all files are in correct locations
4. Verify Python version (3.8+)

## 🎉 You're All Set!

Once setup is complete, you can:
- Make unlimited predictions
- Analyze crop yield patterns
- Share results with your team
- Export data for reports

**Enjoy using AgriPredict AI! 🌾**
