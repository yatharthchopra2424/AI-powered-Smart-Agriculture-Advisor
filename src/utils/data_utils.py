import pandas as pd
import json

# Sample crop data for different states in India
INDIAN_STATES = [
    "Andhra Pradesh", "Assam", "Bihar", "Chhattisgarh", "Gujarat",
    "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka", "Kerala",
    "Madhya Pradesh", "Maharashtra", "Odisha", "Punjab", "Rajasthan",
    "Tamil Nadu", "Telangana", "Uttar Pradesh", "Uttarakhand", "West Bengal"
]

CROPS = [
    "Rice", "Wheat", "Maize", "Cotton", "Sugarcane",
    "Bajra", "Jowar", "Groundnut", "Soybean", "Potato",
    "Onion", "Tomato", "Chickpea", "Pigeon pea", "Sunflower",
    "Mustard", "Barley", "Coconut", "Arhar", "Moong"
]

SEASONS = ["Kharif", "Rabi", "Whole Year", "Summer", "Winter", "Autumn"]

def get_districts_for_state(state):
    """Get sample districts for a state"""
    districts = {
        "Punjab": ["Amritsar", "Ludhiana", "Jalandhar", "Patiala", "Bathinda"],
        "Haryana": ["Ambala", "Karnal", "Panipat", "Hisar", "Rohtak"],
        "Uttar Pradesh": ["Meerut", "Agra", "Kanpur", "Lucknow", "Varanasi"],
        "Maharashtra": ["Mumbai", "Pune", "Nagpur", "Nashik", "Aurangabad"],
        "Karnataka": ["Bangalore", "Mysore", "Belgaum", "Hubli", "Mangalore"],
        "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai", "Salem", "Tiruchirappalli"],
        "West Bengal": ["Kolkata", "Howrah", "Durgapur", "Asansol", "Siliguri"],
        "Gujarat": ["Ahmedabad", "Surat", "Vadodara", "Rajkot", "Bhavnagar"],
        "Rajasthan": ["Jaipur", "Jodhpur", "Udaipur", "Kota", "Ajmer"],
        "Madhya Pradesh": ["Bhopal", "Indore", "Jabalpur", "Gwalior", "Ujjain"],
    }
    return districts.get(state, ["District 1", "District 2", "District 3"])

def get_crop_info():
    """Get crop information"""
    return {
        "crops": CROPS,
        "seasons": SEASONS,
        "states": INDIAN_STATES
    }

def calculate_yield_estimate(crop, season, area):
    """Simple yield estimation based on crop and season"""
    base_yields = {
        "Rice": 2500,
        "Wheat": 3200,
        "Maize": 2800,
        "Cotton": 450,
        "Sugarcane": 70000,
        "Bajra": 1200,
        "Jowar": 1100,
        "Groundnut": 1500,
        "Soybean": 1200,
        "Potato": 22000,
    }
    
    season_multiplier = {
        "Kharif": 1.0,
        "Rabi": 1.1,
        "Whole Year": 0.95,
        "Summer": 0.85,
        "Winter": 1.05,
        "Autumn": 0.9
    }
    
    base = base_yields.get(crop, 1500)
    multiplier = season_multiplier.get(season, 1.0)
    
    return base * multiplier
