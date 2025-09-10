"""
Data loading module for AI 300 Pharmacy Study App
Handles loading and managing drug data
"""

import json
import os
from typing import List, Dict, Any

def load_drugs_data() -> List[Dict[str, Any]]:
    """
    Load drug data from JSON file
    
    Returns:
        List of drug dictionaries
    """
    data_file = os.path.join(os.path.dirname(__file__), '..', 'data', 'sample_drugs.json')
    
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('drugs', [])
    except FileNotFoundError:
        print(f"Warning: {data_file} not found. Using sample data.")
        return get_sample_drugs()
    except json.JSONDecodeError as e:
        print(f"Error parsing JSON: {e}. Using sample data.")
        return get_sample_drugs()

def get_sample_drugs() -> List[Dict[str, Any]]:
    """
    Get sample drug data for development/testing
    
    Returns:
        List of sample drug dictionaries
    """
    return [
        {
            "id": 1,
            "name": "ACE Inhibitor",
            "generic": "Lisinopril",
            "brands": ["Prinivil", "Zestril"],
            "category": "Cardiovascular",
            "year": "P2",
            "semester": "Fall",
            "genre": "Pop",
            "dosage": "20-40mg daily",
            "indications": ["Hypertension", "Heart Failure", "MI", "Diabetic Nephropathy"],
            "contraindications": ["Pregnancy", "Angioedema", "Bilateral Renal Artery Stenosis"],
            "side_effects": ["Dry Cough", "Hyperkalemia", "First Dose Hypotension"],
            "lyrics": {
                "verse1": "When your pressure's running high, feeling dizzy in your head\nThere's an ACE up your sleeve, Lisinopril instead\nBlocks angiotensin two, vasodilation's true\nTwenty to forty mg, once daily will do",
                "chorus": "Li-sin-o-pril, keeping pressure down\nFirst dose hypotension, don't fall to the ground\nWatch that potassium rise, and that dry cough surprise\nContraindicated when pregnant, that's no lie!\nPrinivil and Zestril are the brands you'll find\nKeep these names in mind!",
                "verse2": "Heart failure, MI, diabetic nephropathy\nThis ACE inhibitor works so effectively\nBut watch for angioedema, it's rare but can occur\nAnd with NSAIDs be careful, kidney function might blur"
            }
        },
        {
            "id": 2,
            "name": "Beta Blocker",
            "generic": "Metoprolol",
            "brands": ["Lopressor", "Toprol XL"],
            "category": "Cardiovascular",
            "year": "P2",
            "semester": "Fall",
            "genre": "Rock",
            "dosage": "25-50mg BID",
            "indications": ["Hypertension", "Angina", "Heart Failure", "MI"],
            "contraindications": ["Asthma", "Severe Bradycardia", "Heart Block"],
            "side_effects": ["Bradycardia", "Fatigue", "Depression", "Impotence"],
            "lyrics": {
                "verse1": "When your heart's racing fast, Metoprolol's the key\nBeta one selective, works so effectively\nTwenty five to fifty mg, twice daily you'll see\nBlocks those beta receptors, keeps your heart free",
                "chorus": "Met-o-pro-lol, slowing down your heart\nLopressor and Toprol XL, that's where you start\nWatch for bradycardia, and that fatigue you'll feel\nDon't stop abruptly, withdrawal's real!",
                "verse2": "Hypertension, angina, heart failure too\nThis beta blocker works for me and you\nBut asthma patients beware, it might constrict your air\nAnd with diabetes watch out, it might hide your low blood sugar"
            }
        }
    ]

def filter_drugs(drugs: List[Dict[str, Any]], year: str = "All Years", 
                semester: str = "All Semesters", genre: str = "All Genres") -> List[Dict[str, Any]]:
    """
    Filter drugs based on criteria
    
    Args:
        drugs: List of drug dictionaries
        year: Pharmacy year filter
        semester: Semester filter
        genre: Music genre filter
    
    Returns:
        Filtered list of drugs
    """
    filtered_drugs = drugs.copy()
    
    if year != "All Years":
        year_value = year.split(" - ")[0]  # Extract "P1", "P2", etc.
        filtered_drugs = [drug for drug in filtered_drugs if drug.get('year') == year_value]
    
    if semester != "All Semesters":
        filtered_drugs = [drug for drug in filtered_drugs if drug.get('semester') == semester]
    
    if genre != "All Genres":
        filtered_drugs = [drug for drug in filtered_drugs if drug.get('genre') == genre]
    
    return filtered_drugs
