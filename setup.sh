#!/bin/bash

echo "========================================"
echo "  AgriPredict AI - Setup Script"
echo "========================================"
echo ""

echo "[1/3] Installing dependencies..."
pip install -r requirements.txt
echo ""

echo "[2/3] Checking for data file..."
if [ -f "cleaned_data.csv" ]; then
    echo "Data file found!"
    echo ""
    echo "[3/3] Training model..."
    python train_model.py
    echo ""
    echo "========================================"
    echo "  Setup Complete!"
    echo "========================================"
    echo ""
    echo "To run the application:"
    echo "  streamlit run app.py"
    echo ""
else
    echo "ERROR: cleaned_data.csv not found!"
    echo "Please place your dataset in the root directory."
    echo ""
fi
