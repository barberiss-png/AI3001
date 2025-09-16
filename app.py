

import streamlit as st
import pandas as pd
import random
from datetime import datetime

# Import our custom modules
from src.data_loader import load_drugs_data, filter_drugs
from src.ui_components import (
    render_header, render_sidebar_filters, render_stats_section,
    render_now_playing_section, render_lyrics_section, render_study_modes
)
from src.theme_manager import render_theme_toggle, get_theme_css

# Page configuration
st.set_page_config(
    page_title="AI 300 - Pharmacy Study App",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background-color: #000000;
    }
    
    .main-header {
        text-align: center;
        background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 50%, #E5748F 100%);
        padding: 2rem;
        border-radius: 20px;
        margin-bottom: 2rem;
        color: black;
        border: 3px solid #99EDCC;
    }
    
    .main-container {
        background: transparent;
        padding: 20px;
    }
    
    .main-header h1 {
        font-size: 3rem;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(255,255,255,0.3);
    }
    
    .main-header p {
        font-size: 1.2rem;
        opacity: 0.9;
        margin-bottom: 0.5rem;
    }
    
    .creators {
        font-size: 1rem;
        opacity: 0.8;
        font-style: italic;
    }
    
    .stats-container {
        display: flex;
        justify-content: space-around;
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .stat-card {
        background: #1a1a1a;
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.5);
        flex: 1;
        transition: transform 0.3s ease;
        border: 2px solid #E5748F;
        color: white;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.2);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
        color: #E5748F;
        margin-bottom: 0.5rem;
    }
    
    .stat-label {
        font-size: 1rem;
        color: #666;
    }
    
    .now-playing {
        background: linear-gradient(135deg, #99EDCC 0%, #47D69D 100%);
        border-radius: 15px;
        padding: 2rem;
        margin: 2rem 0;
        color: #333;
    }
    
    .drug-name {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 1rem;
        color: #2d5a3d;
    }
    
    .drug-details {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        margin-bottom: 1.5rem;
    }
    
    .drug-detail-item {
        background: rgba(255, 255, 255, 0.3);
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 1rem;
        color: #2d5a3d;
    }
    
    .audio-player {
        background: rgba(255, 255, 255, 0.2);
        border-radius: 10px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
    }
    
    .player-controls {
        display: flex;
        align-items: center;
        gap: 1rem;
        margin-bottom: 1rem;
    }
    
    .play-btn {
        width: 60px;
        height: 60px;
        border-radius: 50%;
        background: white;
        color: #47D69D;
        border: none;
        cursor: pointer;
        font-size: 24px;
        transition: transform 0.2s;
    }
    
    .play-btn:hover {
        transform: scale(1.1);
    }
    
    .progress-bar {
        flex: 1;
        height: 6px;
        background: rgba(255, 255, 255, 0.4);
        border-radius: 3px;
        position: relative;
        cursor: pointer;
    }
    
    .progress-fill {
        height: 100%;
        background: white;
        border-radius: 3px;
        width: 35%;
        transition: width 0.3s;
    }
    
    .time-display {
        color: #2d5a3d;
        font-size: 1rem;
    }
    
    .volume-control {
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .lyrics-section {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 2rem;
        margin: 2rem 0;
        max-height: 400px;
        overflow-y: auto;
    }
    
    .lyrics-title {
        font-size: 1.5rem;
        font-weight: bold;
        color: #333;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .lyrics-content {
        line-height: 1.8;
        color: #555;
        font-size: 1.1rem;
    }
    
    .verse {
        margin-bottom: 1.5rem;
    }
    
    .chorus {
        font-weight: 600;
        color: #E5748F;
        margin: 1.5rem 0;
        padding-left: 1rem;
        border-left: 3px solid #E5748F;
    }
    
    .highlight {
        background-color: #99EDCC;
        padding: 2px 4px;
        border-radius: 3px;
        font-weight: bold;
        color: #2d5a3d;
    }
    
    .drug-link {
        color: #E5748F;
        text-decoration: none;
        font-weight: bold;
        border-bottom: 2px solid #E5748F;
        cursor: pointer;
        background-color: rgba(229, 116, 143, 0.1);
        padding: 2px 4px;
        border-radius: 4px;
        transition: all 0.2s ease;
    }
    
    .drug-link:hover {
        background-color: #E5748F;
        color: white;
        padding: 2px 4px;
        border-radius: 4px;
        text-decoration: none;
        transform: scale(1.05);
    }
    
    .study-modes {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 1rem;
        margin: 2rem 0;
    }
    
    .study-mode-card {
        background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 100%);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        color: white;
    }
    
    .study-mode-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(229, 116, 143, 0.3);
    }
    
    .study-mode-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .study-mode-title {
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    .study-mode-description {
        opacity: 0.9;
        font-size: 1rem;
    }
    
    /* Ensure sidebar dropdowns work properly */
    .stSelectbox > div > div {
        z-index: 999;
    }
    
    .stSelectbox [data-baseweb="select"] {
        z-index: 999;
    }
    
    .stSelectbox [data-baseweb="popover"] {
        z-index: 1000;
    }
    
    /* Ensure dropdowns close when clicking outside */
    .stSelectbox [data-baseweb="select"]:focus {
        outline: none;
    }
    
    /* Auto-refresh indicator */
    .refresh-indicator {
        color: #E5748F;
        font-size: 0.8rem;
        font-style: italic;
        margin-top: 0.5rem;
    }
    
    /* Smooth transitions for dropdown changes */
    .stSelectbox {
        transition: all 0.3s ease;
    }
    
    /* Make dropdowns clickable to close */
    .stSelectbox [data-baseweb="select"] {
        cursor: pointer;
    }
    
    /* Add click handler for dropdown toggle */
    .stSelectbox [data-baseweb="select"]:hover {
        background-color: rgba(229, 116, 143, 0.1);
    }
    
    @media (max-width: 768px) {
        .drug-details {
            flex-direction: column;
        }
        
        .stats-container {
            flex-direction: column;
            gap: 1rem;
        }
        
        .study-modes {
            grid-template-columns: 1fr;
        }
    }
</style>
""", unsafe_allow_html=True)

# Sample data is now handled in src/data_loader.py

def main():
    # Apply theme CSS
    st.markdown(get_theme_css(), unsafe_allow_html=True)
    
    # Main container with gradient background
    st.markdown("""
    <div class="main-container">
        <div style="max-width: 1200px; margin: 0 auto;">
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="main-header">
        <h1>🎵 AI 300</h1>
        <p>Learn the Top 300 Drugs Through Music</p>
        <div class="creators">Created and developed by Sophia Barberis and Natalie Ayala Yglesias</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Theme toggle in sidebar
    render_theme_toggle()
    
    # Sidebar filters
    year, semester, genre = render_sidebar_filters()
    
    # Load and filter drugs
    drugs = load_drugs_data()
    filtered_drugs = filter_drugs(drugs, year, semester, genre)
    current_drug = filtered_drugs[0] if filtered_drugs else drugs[0]
    
    # Show audio availability info
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎵 Audio Status")
    
    # Count songs with audio
    drugs_with_audio = [drug for drug in drugs if drug.get('audio_file')]
    total_drugs = len(drugs)
    
    st.sidebar.metric("Songs with Audio", f"{len(drugs_with_audio)}/{total_drugs}")
    
    if drugs_with_audio:
        st.sidebar.markdown("**Available Audio:**")
        for drug in drugs_with_audio:
            audio_icon = "🎵" if drug.get('audio_file') else "🔇"
            st.sidebar.markdown(f"{audio_icon} {drug['name']} ({drug.get('genre', 'Unknown')})")
    else:
        st.sidebar.info("No audio files available yet.")
    
    # Stats bar
    st.markdown("""
    <div class="stats-container">
        <div class="stat-card">
            <div class="stat-number">42</div>
            <div class="stat-label">Songs Played</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">156</div>
            <div class="stat-label">Drugs Studied</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">78%</div>
            <div class="stat-label">Completion</div>
        </div>
        <div class="stat-card">
            <div class="stat-number">3.5h</div>
            <div class="stat-label">Study Time</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Now Playing Section
    st.markdown(f"""
    <div class="now-playing">
        <div class="drug-info">
            <div class="drug-name">{current_drug['name']}</div>
            <div class="drug-details">
                <span class="drug-detail-item">{current_drug['year']} - {current_drug['semester']}</span>
                <span class="drug-detail-item">{current_drug['genre']} Genre</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Audio Player Section - Using Streamlit's built-in audio player
    st.markdown("### 🎵 Audio Player")
    
    if current_drug.get('audio_file'):
        audio_file_path = current_drug['audio_file']
        
        # Check if audio file exists
        import os
        if os.path.exists(audio_file_path):
            st.audio(audio_file_path, format="audio/mp3")
            st.success(f"🎵 Now playing: {current_drug['name']} ({current_drug.get('genre', 'Unknown Genre')})")
        else:
            st.warning(f"⚠️ Audio file not found: {audio_file_path}")
            st.info("Please ensure the MP3 file is in the correct location.")
    else:
        st.info("🎵 No audio file available for this song. Audio will be added soon!")
        st.markdown("""
        <div style="background: linear-gradient(135deg, #99EDCC 0%, #47D69D 100%); 
                    padding: 1rem; border-radius: 10px; margin: 1rem 0; text-align: center;">
            <p style="color: #2d5a3d; margin: 0; font-weight: bold;">
                🎶 Audio files are being integrated! Check back soon for the full musical experience.
            </p>
        </div>
        """, unsafe_allow_html=True)
    
    # Add JavaScript for audio player, flashcard functionality, and dropdown toggle
    st.markdown("""
    <script>
    function togglePlay() {
        const btn = document.querySelector('.play-btn');
        if (btn.textContent === '▶️') {
            btn.textContent = '⏸️';
        } else {
            btn.textContent = '▶️';
        }
    }
    
    function seekAudio(event) {
        const progressBar = event.currentTarget;
        const rect = progressBar.getBoundingClientRect();
        const clickX = event.clientX - rect.left;
        const percentage = (clickX / rect.width) * 100;
        const progressFill = progressBar.querySelector('.progress-fill');
        progressFill.style.width = percentage + '%';
    }
    
    function setVolume(value) {
        console.log('Volume set to:', value);
    }
    
    function showFlashcard(term, title, description) {
        console.log('showFlashcard called with:', term, title, description);
        
        // Remove any existing modals first
        const existingModals = document.querySelectorAll('.drug-flashcard-modal');
        existingModals.forEach(modal => modal.remove());
        
        const modal = document.createElement('div');
        modal.className = 'drug-flashcard-modal';
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.85);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 10000;
            animation: fadeIn 0.3s ease-in-out;
        `;
        
        const card = document.createElement('div');
        card.style.cssText = `
            background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 50%, #E5748F 100%);
            border-radius: 20px;
            padding: 2rem;
            max-width: 650px;
            width: 90%;
            text-align: center;
            color: #333;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.4);
            border: 3px solid #99EDCC;
            max-height: 85vh;
            overflow-y: auto;
            animation: slideIn 0.3s ease-out;
            position: relative;
        `;
        
        // Add study tips based on drug type
        let studyTips = '';
        if (title.includes('Suffix')) {
            studyTips = '<div style="background: rgba(255,255,255,0.3); padding: 1rem; border-radius: 10px; margin: 1rem 0;"><strong>💡 Study Tip:</strong> Look for this suffix in drug names to identify the drug class!</div>';
        } else if (title.includes('Brand')) {
            studyTips = '<div style="background: rgba(255,255,255,0.3); padding: 1rem; border-radius: 10px; margin: 1rem 0;"><strong>💡 Study Tip:</strong> Brand names are often easier to remember - try to associate them with their generic names!</div>';
        } else if (title.includes('Generic')) {
            studyTips = '<div style="background: rgba(255,255,255,0.3); padding: 1rem; border-radius: 10px; margin: 1rem 0;"><strong>💡 Study Tip:</strong> Generic names often follow naming patterns - look for common suffixes!</div>';
        }
        
        card.innerHTML = `
            <div style="position: absolute; top: 1rem; right: 1rem;">
                <button onclick="this.closest('.drug-flashcard-modal').remove()" style="
                    background: rgba(255,255,255,0.3);
                    border: none;
                    border-radius: 50%;
                    width: 40px;
                    height: 40px;
                    font-size: 1.5rem;
                    cursor: pointer;
                    color: #2d5a3d;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    transition: all 0.2s;
                " onmouseover="this.style.background='rgba(255,255,255,0.5)'" onmouseout="this.style.background='rgba(255,255,255,0.3)'">
                    ×
                </button>
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem; margin-top: 1rem;">
                <h2 style="color: #2d5a3d; margin: 0; font-size: 2rem;">${title}</h2>
                <span style="background: #99EDCC; color: #2d5a3d; padding: 0.5rem 1rem; border-radius: 15px; font-weight: bold; font-size: 0.9rem;">💊 DRUG CARD</span>
            </div>
            <h3 style="color: #E5748F; margin-bottom: 1.5rem; font-size: 1.8rem; text-shadow: 1px 1px 2px rgba(0,0,0,0.1);">${term}</h3>
            <p style="font-size: 1.2rem; line-height: 1.6; margin-bottom: 1.5rem; background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 10px;">${description}</p>
            ${studyTips}
            <div style="display: flex; gap: 1rem; justify-content: center; margin-top: 2rem;">
                <button onclick="this.closest('.drug-flashcard-modal').remove()" style="
                    background: #99EDCC;
                    color: #2d5a3d;
                    border: none;
                    padding: 1rem 2rem;
                    border-radius: 25px;
                    font-size: 1.1rem;
                    font-weight: bold;
                    cursor: pointer;
                    transition: transform 0.2s;
                " onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    ✅ Got it!
                </button>
                <button onclick="this.closest('.drug-flashcard-modal').remove()" style="
                    background: #E5748F;
                    color: white;
                    border: none;
                    padding: 1rem 2rem;
                    border-radius: 25px;
                    font-size: 1.1rem;
                    font-weight: bold;
                    cursor: pointer;
                    transition: transform 0.2s;
                " onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
                    🔄 Review Again
                </button>
            </div>
        `;
        
        modal.appendChild(card);
        document.body.appendChild(modal);
        
        // Close on background click
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.remove();
            }
        });
        
        // Add keyboard support
        const handleKeyPress = (e) => {
            if (e.key === 'Escape') {
                modal.remove();
                document.removeEventListener('keydown', handleKeyPress);
            }
        };
        document.addEventListener('keydown', handleKeyPress);
        
        // Add CSS animations
        if (!document.getElementById('flashcard-styles')) {
            const style = document.createElement('style');
            style.id = 'flashcard-styles';
            style.textContent = `
                @keyframes fadeIn {
                    from { opacity: 0; }
                    to { opacity: 1; }
                }
                @keyframes slideIn {
                    from { 
                        opacity: 0;
                        transform: translateY(-50px) scale(0.9);
                    }
                    to { 
                        opacity: 1;
                        transform: translateY(0) scale(1);
                    }
                }
            `;
            document.head.appendChild(style);
        }
    }
    
    // Simple hover effects for dropdowns
    document.addEventListener('DOMContentLoaded', function() {
        const selectboxes = document.querySelectorAll('.stSelectbox [data-baseweb="select"]');
        
        selectboxes.forEach(selectbox => {
            selectbox.addEventListener('mouseenter', function() {
                this.style.backgroundColor = 'rgba(229, 116, 143, 0.1)';
            });
            
            selectbox.addEventListener('mouseleave', function() {
                this.style.backgroundColor = '';
            });
        });
    });
    </script>
    """, unsafe_allow_html=True)
    
    # Display lyrics with highlighted drug names and hyperlinkable prefixes/suffixes
    lyrics = current_drug['lyrics']
    
    # Function to create hyperlinkable drug parts with flashcard functionality
    def create_drug_links(text, drug_name, generic_name, brands):
        # Extract drug names from the text (both generic and brand names)
        import re
        
        # Common drug name patterns
        drug_patterns = [
            # Brand names (capitalized, often in quotes or bold)
            r'\*\*([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)*)\*\*',  # Bold drug names
            r'([A-Z][a-zA-Z]+(?: [A-Z][a-zA-Z]+)*)',  # Capitalized drug names
        ]
        
        # Drug name mappings for flashcards (cleaned descriptions to prevent nested links)
        drug_info = {
            # Cardiovascular drugs
            'Entresto': ('Entresto', 'Brand Name', 'ARB/Neprilysin inhibitor for heart failure'),
            'Ranolazine': ('Ranolazine', 'Generic Name', 'Antianginal agent for chronic angina'),
            'Nitro-Stat': ('Nitro-Stat', 'Brand Name', 'Vasodilator for angina relief'),
            'Imdur': ('Imdur', 'Brand Name', 'Long-acting nitrate for angina'),
            'Digoxin': ('Digoxin', 'Generic Name', 'Cardiac glycoside for heart failure'),
            'Amiodarone': ('Amiodarone', 'Generic Name', 'Class III antiarrhythmic'),
            'Dabigatran': ('Dabigatran', 'Generic Name', 'Direct thrombin inhibitor (DOAC)'),
            'Eliquis': ('Eliquis', 'Brand Name', 'Factor Xa inhibitor (DOAC)'),
            'Xarelto': ('Xarelto', 'Brand Name', 'Factor Xa inhibitor (DOAC)'),
            'Lovenox': ('Lovenox', 'Brand Name', 'Low molecular weight heparin'),
            'Warfarin': ('Warfarin', 'Generic Name', 'Vitamin K antagonist anticoagulant'),
            'Coumadin': ('Coumadin', 'Brand Name', 'Vitamin K antagonist anticoagulant'),
            'Aggrenox': ('Aggrenox', 'Brand Name', 'Antiplatelet combination'),
            'Effient': ('Effient', 'Brand Name', 'P2Y12 receptor antagonist'),
            'Plavix': ('Plavix', 'Brand Name', 'P2Y12 receptor antagonist'),
            'Brilinta': ('Brilinta', 'Brand Name', 'P2Y12 receptor antagonist'),
            'Cardura': ('Cardura', 'Brand Name', 'Alpha-1 blocker for BPH/hypertension'),
            'Hytrin': ('Hytrin', 'Brand Name', 'Alpha-1 blocker for BPH/hypertension'),
            'Catapres': ('Catapres', 'Brand Name', 'Alpha-2 agonist for hypertension'),
            'Avapro': ('Avapro', 'Brand Name', 'Angiotensin receptor blocker (ARB)'),
            'Diovan': ('Diovan', 'Brand Name', 'Angiotensin receptor blocker (ARB)'),
            'Cozaar': ('Cozaar', 'Brand Name', 'Angiotensin receptor blocker (ARB)'),
            'Lotensin': ('Lotensin', 'Brand Name', 'ACE inhibitor'),
            'Vasotec': ('Vasotec', 'Brand Name', 'ACE inhibitor'),
            'Monopril': ('Monopril', 'Brand Name', 'ACE inhibitor'),
            'Zestril': ('Zestril', 'Brand Name', 'ACE inhibitor'),
            'Prinivil': ('Prinivil', 'Brand Name', 'ACE inhibitor'),
            'Trandate': ('Trandate', 'Brand Name', 'Alpha-beta blocker'),
            'Coreg': ('Coreg', 'Brand Name', 'Alpha-beta blocker'),
            'Tenormin': ('Tenormin', 'Brand Name', 'Beta-1 selective blocker'),
            'Zebeta': ('Zebeta', 'Brand Name', 'Beta-1 selective blocker'),
            'Toprol XL': ('Toprol XL', 'Brand Name', 'Extended release beta blocker'),
            'Lopressor': ('Lopressor', 'Brand Name', 'Immediate release beta blocker'),
            'Bystolic': ('Bystolic', 'Brand Name', 'Beta-1 selective blocker'),
            'Inderal': ('Inderal', 'Brand Name', 'Non-selective beta blocker'),
            'Lasix': ('Lasix', 'Brand Name', 'Loop diuretic'),
            'Demadex': ('Demadex', 'Brand Name', 'Loop diuretic'),
            'Dyazide': ('Dyazide', 'Brand Name', 'Potassium-sparing/thiazide combination'),
            'Maxzide': ('Maxzide', 'Brand Name', 'Potassium-sparing/thiazide combination'),
            'Inspra': ('Inspra', 'Brand Name', 'Aldosterone antagonist'),
            'Aldactone': ('Aldactone', 'Brand Name', 'Aldosterone antagonist'),
            'Hygroton': ('Hygroton', 'Brand Name', 'Thiazide diuretic'),
            'Microzide': ('Microzide', 'Brand Name', 'Thiazide diuretic'),
            'Hydralazine': ('Hydralazine', 'Generic Name', 'Direct-acting vasodilator for hypertension'),
            'Welchol': ('Welchol', 'Brand Name', 'Bile acid sequestrant'),
            'Zetia': ('Zetia', 'Brand Name', 'Cholesterol absorption inhibitor'),
            'TriCor': ('TriCor', 'Brand Name', 'Fibrate for triglycerides'),
            'Trilipix': ('Trilipix', 'Brand Name', 'Fibrate for triglycerides'),
            'Lipitor': ('Lipitor', 'Brand Name', 'HMG-CoA reductase inhibitor (statin)'),
            'Mevacor': ('Mevacor', 'Brand Name', 'HMG-CoA reductase inhibitor (statin)'),
            'Pravachol': ('Pravachol', 'Brand Name', 'HMG-CoA reductase inhibitor (statin)'),
            'Crestor': ('Crestor', 'Brand Name', 'HMG-CoA reductase inhibitor (statin)'),
            'Zocor': ('Zocor', 'Brand Name', 'HMG-CoA reductase inhibitor (statin)'),
            'Lovaza': ('Lovaza', 'Brand Name', 'Omega-3 fatty acids for hypertriglyceridemia'),
            'Norvasc': ('Norvasc', 'Brand Name', 'Dihydropyridine calcium channel blocker'),
            'Plendil': ('Plendil', 'Brand Name', 'Dihydropyridine calcium channel blocker'),
            'Procardia XL': ('Procardia XL', 'Brand Name', 'Dihydropyridine calcium channel blocker'),
            'Cardizem': ('Cardizem', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Cartia': ('Cartia', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Taztia': ('Taztia', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Calan': ('Calan', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Isoptin': ('Isoptin', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Verelan': ('Verelan', 'Brand Name', 'Non-dihydropyridine calcium channel blocker'),
            'Sudafed': ('Sudafed', 'Brand Name', 'Decongestant'),
            'Zyrtec': ('Zyrtec', 'Brand Name', 'Second-generation antihistamine'),
            'Allegra': ('Allegra', 'Brand Name', 'Second-generation antihistamine'),
            'Xyzal': ('Xyzal', 'Brand Name', 'Second-generation antihistamine'),
            'Benadryl': ('Benadryl', 'Brand Name', 'First-generation antihistamine'),
            
            # Antimalarial & Anthelmintic
            'Hydroxychloroquine': ('Hydroxychloroquine', 'Generic Name', 'Amino-quinoline for malaria and autoimmune diseases'),
            'Plaquenil': ('Plaquenil', 'Brand Name', 'Amino-quinoline for malaria and autoimmune diseases'),
            'Albendazole': ('Albendazole', 'Generic Name', 'Anthelmintic for parasitic infections'),
            'Albenza': ('Albenza', 'Brand Name', 'Anthelmintic for parasitic infections'),
            
            # Carbapenems & Cephalosporins
            'Meropenem': ('Meropenem', 'Generic Name', 'Carbapenem antibiotic for resistant infections'),
            'Merrem': ('Merrem', 'Brand Name', 'Carbapenem antibiotic for resistant infections'),
            'Cefazolin': ('Cefazolin', 'Generic Name', 'First-generation cephalosporin'),
            'Ancef': ('Ancef', 'Brand Name', 'First-generation cephalosporin'),
            'Cephalexin': ('Cephalexin', 'Generic Name', 'First-generation cephalosporin'),
            'Keflex': ('Keflex', 'Brand Name', 'First-generation cephalosporin'),
            'Cefuroxime': ('Cefuroxime', 'Generic Name', 'Second-generation cephalosporin'),
            'Ceftin': ('Ceftin', 'Brand Name', 'Second-generation cephalosporin'),
            'Cefdinir': ('Cefdinir', 'Generic Name', 'Third-generation cephalosporin'),
            'Omnicef': ('Omnicef', 'Brand Name', 'Third-generation cephalosporin'),
            'Cefepime': ('Cefepime', 'Generic Name', 'Fourth-generation cephalosporin'),
            'Maxipime': ('Maxipime', 'Brand Name', 'Fourth-generation cephalosporin'),
            
            # Fluoroquinolones
            'Ciprofloxacin': ('Ciprofloxacin', 'Generic Name', 'Fluoroquinolone antibiotic'),
            'Cipro': ('Cipro', 'Brand Name', 'Fluoroquinolone antibiotic'),
            'Levofloxacin': ('Levofloxacin', 'Generic Name', 'Fluoroquinolone antibiotic'),
            'Levaquin': ('Levaquin', 'Brand Name', 'Fluoroquinolone antibiotic'),
            'Moxifloxacin': ('Moxifloxacin', 'Generic Name', 'Fluoroquinolone antibiotic'),
            'Avelox': ('Avelox', 'Brand Name', 'Fluoroquinolone antibiotic'),
            
            # Macrolides & Glycopeptides
            'Vancomycin': ('Vancomycin', 'Generic Name', 'Glycopeptide antibiotic for MRSA'),
            'Vancocin': ('Vancocin', 'Brand Name', 'Glycopeptide antibiotic for MRSA'),
            'Clindamycin': ('Clindamycin', 'Generic Name', 'Lincosamide antibiotic'),
            'Cleocin': ('Cleocin', 'Brand Name', 'Lincosamide antibiotic'),
            'Azithromycin': ('Azithromycin', 'Generic Name', 'Macrolide antibiotic'),
            'Zithromax': ('Zithromax', 'Brand Name', 'Macrolide antibiotic'),
            'Clarithromycin': ('Clarithromycin', 'Generic Name', 'Macrolide antibiotic'),
            'Biaxin': ('Biaxin', 'Brand Name', 'Macrolide antibiotic'),
            'Fidaxomicin': ('Fidaxomicin', 'Generic Name', 'Macrolide for C. diff'),
            'Dificid': ('Dificid', 'Brand Name', 'Macrolide for C. diff'),
            
            # Miscellaneous Antibiotics
            'Nitrofurantoin': ('Nitrofurantoin', 'Generic Name', 'Nitrofuran antibiotic for UTIs'),
            'Macrobid': ('Macrobid', 'Brand Name', 'Nitrofuran antibiotic for UTIs'),
            'Trimethoprim': ('Trimethoprim', 'Generic Name', 'Sulfonamide antibiotic'),
            'Sulfamethoxazole': ('Sulfamethoxazole', 'Generic Name', 'Sulfonamide antibiotic'),
            'Bactrim': ('Bactrim', 'Brand Name', 'Sulfonamide combination'),
            'Chlorhexidine': ('Chlorhexidine', 'Generic Name', 'Antiseptic oral rinse'),
            'Peridex': ('Peridex', 'Brand Name', 'Antiseptic oral rinse'),
            'Linezolid': ('Linezolid', 'Generic Name', 'Oxazolidinone antibiotic'),
            'Zyvox': ('Zyvox', 'Brand Name', 'Oxazolidinone antibiotic'),
            'Amoxicillin': ('Amoxicillin', 'Generic Name', 'Penicillin antibiotic'),
            'Amoxil': ('Amoxil', 'Brand Name', 'Penicillin antibiotic'),
            'Augmentin': ('Augmentin', 'Brand Name', 'Penicillin combination'),
            'Penicillin V': ('Penicillin V', 'Generic Name', 'Original penicillin'),
            'Pen VK': ('Pen VK', 'Brand Name', 'Original penicillin'),
            'Zosyn': ('Zosyn', 'Brand Name', 'Penicillin combination'),
            'Rifaximin': ('Rifaximin', 'Generic Name', 'Rifamycin antibiotic for GI infections'),
            'Xifaxan': ('Xifaxan', 'Brand Name', 'Rifamycin antibiotic for GI infections'),
            'Doxycycline': ('Doxycycline', 'Generic Name', 'Tetracycline antibiotic'),
            'Doryx': ('Doryx', 'Brand Name', 'Tetracycline antibiotic'),
            'Minocycline': ('Minocycline', 'Generic Name', 'Tetracycline antibiotic'),
            'Minocin': ('Minocin', 'Brand Name', 'Tetracycline antibiotic'),
            'Solodyn': ('Solodyn', 'Brand Name', 'Tetracycline antibiotic'),
            
            # Antifungals
            'Amphotericin B': ('Amphotericin B', 'Generic Name', 'Polyene antifungal'),
            'Fungizone': ('Fungizone', 'Brand Name', 'Polyene antifungal'),
            'Nystatin': ('Nystatin', 'Generic Name', 'Polyene antifungal'),
            'Bio-Statin': ('Bio-Statin', 'Brand Name', 'Polyene antifungal'),
            'Fluconazole': ('Fluconazole', 'Generic Name', 'Azole antifungal'),
            'Diflucan': ('Diflucan', 'Brand Name', 'Azole antifungal'),
            'Micafungin': ('Micafungin', 'Generic Name', 'Echinocandin antifungal'),
            'Mycamine': ('Mycamine', 'Brand Name', 'Echinocandin antifungal'),
            'Ketoconazole': ('Ketoconazole', 'Generic Name', 'Azole antifungal'),
            'Nizoral': ('Nizoral', 'Brand Name', 'Azole antifungal'),
            
            # Hepatitis & Antivirals
            'Mavyret': ('Mavyret', 'Brand Name', 'Hepatitis C treatment'),
            'Baraclude': ('Baraclude', 'Brand Name', 'Hepatitis B treatment'),
            'Entecavir': ('Entecavir', 'Generic Name', 'Hepatitis B treatment'),
            'Alinia': ('Alinia', 'Brand Name', 'Antiprotozoal agent'),
            'Nitazoxanide': ('Nitazoxanide', 'Generic Name', 'Antiprotozoal agent'),
            'Flagyl': ('Flagyl', 'Brand Name', 'Antiprotozoal/antibiotic'),
            'Metronidazole': ('Metronidazole', 'Generic Name', 'Antiprotozoal/antibiotic'),
            'Tivicay': ('Tivicay', 'Brand Name', 'HIV integrase inhibitor'),
            'Dolutegravir': ('Dolutegravir', 'Generic Name', 'HIV integrase inhibitor'),
            'Biktarvy': ('Biktarvy', 'Brand Name', 'HIV combination'),
            'Reyataz': ('Reyataz', 'Brand Name', 'HIV protease inhibitor'),
            'Atazanavir': ('Atazanavir', 'Generic Name', 'HIV protease inhibitor'),
            'Truvada': ('Truvada', 'Brand Name', 'HIV prevention/treatment'),
            'Zovirax': ('Zovirax', 'Brand Name', 'Antiviral for herpes'),
            'Acyclovir': ('Acyclovir', 'Generic Name', 'Antiviral for herpes'),
            'Valtrex': ('Valtrex', 'Brand Name', 'Antiviral for herpes'),
            'Valacyclovir': ('Valacyclovir', 'Generic Name', 'Antiviral for herpes'),
            'Tamiflu': ('Tamiflu', 'Brand Name', 'Antiviral for influenza'),
            'Oseltamivir': ('Oseltamivir', 'Generic Name', 'Antiviral for influenza'),
            
            # Vaccines
            'Fluzone': ('Fluzone', 'Brand Name', 'Influenza vaccine - Seasonal flu protection'),
            'Fluvirin': ('Fluvirin', 'Brand Name', 'Influenza vaccine - Seasonal flu protection'),
            'Prevnar': ('Prevnar', 'Brand Name', 'Pneumococcal conjugate vaccine - PCV13'),
            'Pneumovax': ('Pneumovax', 'Brand Name', 'Pneumococcal polysaccharide vaccine - PPSV23'),
            'Adacel': ('Adacel', 'Brand Name', 'Tdap vaccine - Tetanus, diphtheria, pertussis'),
            'Boostrix': ('Boostrix', 'Brand Name', 'Tdap vaccine - Tetanus, diphtheria, pertussis'),
            'Shingrix': ('Shingrix', 'Brand Name', 'Herpes zoster vaccine - Shingles prevention'),
            'Menquadfi': ('Menquadfi', 'Brand Name', 'Meningococcal conjugate vaccine - MenACWY'),
            'Menveo': ('Menveo', 'Brand Name', 'Meningococcal conjugate vaccine - MenACWY'),
            'Trumenba': ('Trumenba', 'Brand Name', 'Meningococcal B vaccine - MenB'),
            'Bexsero': ('Bexsero', 'Brand Name', 'Meningococcal B vaccine - MenB'),
            'Gardasil 9': ('Gardasil 9', 'Brand Name', 'HPV vaccine - Human papillomavirus prevention'),
            'Engerix-B': ('Engerix-B', 'Brand Name', 'Hepatitis B vaccine - HBV prevention'),
            'Heplisav': ('Heplisav', 'Brand Name', 'Hepatitis B vaccine - HBV prevention'),
            'Recombivax': ('Recombivax', 'Brand Name', 'Hepatitis B vaccine - HBV prevention'),
            'Prehebrio': ('Prehebrio', 'Brand Name', 'Hepatitis B vaccine - HBV prevention'),
            'Varivax': ('Varivax', 'Brand Name', 'Varicella vaccine - Chickenpox prevention'),
            'Comirnaty': ('Comirnaty', 'Brand Name', 'COVID-19 vaccine - Pfizer-BioNTech mRNA'),
            'Spikevax': ('Spikevax', 'Brand Name', 'COVID-19 vaccine - Moderna mRNA'),
            
            # Additional drugs from lyrics
            'Finasteride': ('Finasteride', 'Generic Name', '5-alpha reductase inhibitor'),
            'Propecia': ('Propecia', 'Brand Name', '5-alpha reductase inhibitor for BPH/hair loss'),
            'Proscar': ('Proscar', 'Brand Name', '5-alpha reductase inhibitor for BPH'),
            'Donepezil': ('Donepezil', 'Generic Name', 'Acetylcholinesterase inhibitor for dementia'),
            'Aricept': ('Aricept', 'Brand Name', 'Acetylcholinesterase inhibitor for dementia'),
            'Tamsulosin': ('Tamsulosin', 'Generic Name', 'Alpha-1 blocker for BPH'),
            'Flomax': ('Flomax', 'Brand Name', 'Alpha-1 blocker for BPH'),
            'Tizanidine': ('Tizanidine', 'Generic Name', 'Alpha-2 agonist muscle relaxant'),
            'Zanaflex': ('Zanaflex', 'Brand Name', 'Alpha-2 agonist muscle relaxant'),
            'Lidocaine': ('Lidocaine', 'Generic Name', 'Local anesthetic'),
            'Lidoderm': ('Lidoderm', 'Brand Name', 'Local anesthetic patch'),
            'Oxybutynin': ('Oxybutynin', 'Generic Name', 'Anticholinergic for overactive bladder'),
            'Oxytrol': ('Oxytrol', 'Brand Name', 'Anticholinergic for overactive bladder'),
            'Mirabegron': ('Mirabegron', 'Generic Name', 'Beta-3 agonist for overactive bladder'),
            'Myrbetriq': ('Myrbetriq', 'Brand Name', 'Beta-3 agonist for overactive bladder'),
            'Klor-Con': ('Klor-Con', 'Brand Name', 'Potassium supplement'),
            'Finerenone': ('Finerenone', 'Generic Name', 'Mineralocorticoid receptor antagonist'),
            'Kerendia': ('Kerendia', 'Brand Name', 'Mineralocorticoid receptor antagonist'),
            'Sildenafil': ('Sildenafil', 'Generic Name', 'PDE-5 inhibitor'),
            'Viagra': ('Viagra', 'Brand Name', 'PDE-5 inhibitor for erectile dysfunction'),
            'Revatio': ('Revatio', 'Brand Name', 'PDE-5 inhibitor for pulmonary hypertension'),
            'Tadalafil': ('Tadalafil', 'Generic Name', 'PDE-5 inhibitor'),
            'Cialis': ('Cialis', 'Brand Name', 'PDE-5 inhibitor for erectile dysfunction'),
            'Adcirca': ('Adcirca', 'Brand Name', 'PDE-5 inhibitor for pulmonary hypertension'),
            'Cholecalciferol': ('Cholecalciferol', 'Generic Name', 'Vitamin D3 supplement'),
            'Delta D3': ('Delta D3', 'Brand Name', 'Vitamin D3 supplement'),
        }
        
        # Process drug names in the text - handle bold first, then regular
        import re
        
        # First pass: Handle all bold drug names (**drug**)
        for drug, (display, category, description) in drug_info.items():
            if f'**{drug}**' in text:
                text = text.replace(f'**{drug}**', f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{category}\', \'{description}\')"><strong>{drug}</strong></a>')
        
        # Second pass: Handle regular drug names (not in bold, not already in links)
        # Sort by length (longest first) to avoid partial matches
        sorted_drugs = sorted(drug_info.items(), key=lambda x: len(x[0]), reverse=True)
        
        for drug, (display, category, description) in sorted_drugs:
            # Skip if already processed in bold format
            if f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{category}\', \'{description}\')"><strong>{drug}</strong></a>' in text:
                continue
                
            # Skip if already processed in regular format
            if f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{category}\', \'{description}\')">{drug}</a>' in text:
                continue
            
            # Use word boundaries to avoid partial matches
            pattern = r'\b' + re.escape(drug) + r'\b'
            replacement = f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{category}\', \'{description}\')">{drug}</a>'
            text = re.sub(pattern, replacement, text)
        
        
        # Make common drug prefixes/suffixes hyperlinkable
        prefixes_suffixes = {
            'pril': ('pril', 'ACE Inhibitor Suffix', 'Drugs ending in -pril are ACE inhibitors (e.g., lisinopril, enalapril)'),
            'olol': ('olol', 'Beta Blocker Suffix', 'Drugs ending in -olol are beta blockers (e.g., metoprolol, propranolol)'),
            'sartan': ('sartan', 'ARB Suffix', 'Drugs ending in -sartan are angiotensin receptor blockers (e.g., losartan, valsartan)'),
            'statin': ('statin', 'Statin Suffix', 'Drugs ending in -statin are HMG-CoA reductase inhibitors (e.g., atorvastatin, simvastatin)'),
            'prazole': ('prazole', 'PPI Suffix', 'Drugs ending in -prazole are proton pump inhibitors (e.g., omeprazole, pantoprazole)'),
            'mycin': ('mycin', 'Antibiotic Suffix', 'Many antibiotics end in -mycin (e.g., azithromycin, clarithromycin)'),
            'cillin': ('cillin', 'Penicillin Suffix', 'Penicillin antibiotics end in -cillin (e.g., amoxicillin, ampicillin)'),
            'floxacin': ('floxacin', 'Fluoroquinolone Suffix', 'Fluoroquinolone antibiotics end in -floxacin (e.g., ciprofloxacin, levofloxacin)'),
        }
        
        # Process suffixes
        for suffix, (display, title, description) in prefixes_suffixes.items():
            text = text.replace(suffix, f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{title}\', \'{description}\')">{suffix}</a>')
        
        return text
    
    # Process all verses and create a comprehensive lyrics display
    st.markdown("### 📝 Lyrics")
    
    
    # Create a container for all lyrics
    with st.container():
        # Verse 1
        if 'verse1' in lyrics:
            st.markdown("**Verse 1:**")
            verse1_html = create_drug_links(lyrics['verse1'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse1_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 2
        if 'verse2' in lyrics:
            st.markdown("**Verse 2:**")
            verse2_html = create_drug_links(lyrics['verse2'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse2_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 3
        if 'verse3' in lyrics:
            st.markdown("**Verse 3:**")
            verse3_html = create_drug_links(lyrics['verse3'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse3_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 4
        if 'verse4' in lyrics:
            st.markdown("**Verse 4:**")
            verse4_html = create_drug_links(lyrics['verse4'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse4_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 5
        if 'verse5' in lyrics:
            st.markdown("**Verse 5:**")
            verse5_html = create_drug_links(lyrics['verse5'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse5_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 6
        if 'verse6' in lyrics:
            st.markdown("**Verse 6:**")
            verse6_html = create_drug_links(lyrics['verse6'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse6_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 7
        if 'verse7' in lyrics:
            st.markdown("**Verse 7:**")
            verse7_html = create_drug_links(lyrics['verse7'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse7_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 8
        if 'verse8' in lyrics:
            st.markdown("**Verse 8:**")
            verse8_html = create_drug_links(lyrics['verse8'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse8_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 9
        if 'verse9' in lyrics:
            st.markdown("**Verse 9:**")
            verse9_html = create_drug_links(lyrics['verse9'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse9_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 10
        if 'verse10' in lyrics:
            st.markdown("**Verse 10:**")
            verse10_html = create_drug_links(lyrics['verse10'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse10_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 11
        if 'verse11' in lyrics:
            st.markdown("**Verse 11:**")
            verse11_html = create_drug_links(lyrics['verse11'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse11_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Verse 12
        if 'verse12' in lyrics:
            st.markdown("**Verse 12:**")
            verse12_html = create_drug_links(lyrics['verse12'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(verse12_html, unsafe_allow_html=True)
            st.markdown("")  # Add spacing
        
        # Chorus
        if 'chorus' in lyrics:
            st.markdown("**Chorus:**")
            chorus_html = create_drug_links(lyrics['chorus'], current_drug['name'], current_drug['generic'], current_drug['brands'])
            st.markdown(chorus_html, unsafe_allow_html=True)
    
    # Study Modes Section
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📝 Quiz Mode", use_container_width=True):
            st.info("Starting Quiz Mode! This feature will be implemented in the full application.")
    
    with col2:
        if st.button("🃏 Flashcards", use_container_width=True):
            st.info("Starting Flashcards! This feature will be implemented in the full application.")
    
    # Close main container
    st.markdown("""
        </div>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
