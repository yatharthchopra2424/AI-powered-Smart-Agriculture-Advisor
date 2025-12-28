"""
Quick test script to verify the setup
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    
    try:
        import pandas
        print("✓ pandas")
    except ImportError:
        print("✗ pandas - NOT INSTALLED")
        return False
    
    try:
        import numpy
        print("✓ numpy")
    except ImportError:
        print("✗ numpy - NOT INSTALLED")
        return False
    
    try:
        import sklearn
        print("✓ scikit-learn")
    except ImportError:
        print("✗ scikit-learn - NOT INSTALLED")
        return False
    
    try:
        import streamlit
        print("✓ streamlit")
    except ImportError:
        print("✗ streamlit - NOT INSTALLED")
        return False
    
    try:
        import plotly
        print("✓ plotly")
    except ImportError:
        print("✗ plotly - NOT INSTALLED")
        return False
    
    return True

def test_structure():
    """Test if project structure is correct"""
    print("\nTesting project structure...")
    
    required_dirs = [
        'src',
        'src/data',
        'src/models',
        'src/utils',
        'frontend',
        'frontend/pages',
        'frontend/components',
        'frontend/styles',
        'models_saved',
        'notebooks'
    ]
    
    all_exist = True
    for dir_path in required_dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path}/")
        else:
            print(f"✗ {dir_path}/ - MISSING")
            all_exist = False
    
    return all_exist

def test_files():
    """Test if required files exist"""
    print("\nTesting required files...")
    
    required_files = [
        'app.py',
        'train_model.py',
        'requirements.txt',
        'README.md',
        'frontend/styles/main.css',
        'src/data/data_processor.py',
        'src/models/model_trainer.py',
        'src/models/predictor.py'
    ]
    
    all_exist = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} - MISSING")
            all_exist = False
    
    return all_exist

def main():
    print("="*50)
    print("AgriPredict AI - Setup Test")
    print("="*50)
    print()
    
    imports_ok = test_imports()
    structure_ok = test_structure()
    files_ok = test_files()
    
    print("\n" + "="*50)
    if imports_ok and structure_ok and files_ok:
        print("✓ All tests passed!")
        print("="*50)
        print("\nYou're ready to go!")
        print("\nNext steps:")
        print("1. Place your 'cleaned_data.csv' in the root directory")
        print("2. Run: python train_model.py")
        print("3. Run: streamlit run app.py")
    else:
        print("✗ Some tests failed!")
        print("="*50)
        print("\nPlease fix the issues above before proceeding.")
    print()

if __name__ == "__main__":
    main()
