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
        border-bottom: 1px dotted #E5748F;
        cursor: pointer;
    }
    
    .drug-link:hover {
        background-color: #E5748F;
        color: white;
        padding: 1px 3px;
        border-radius: 3px;
        text-decoration: none;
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
    
    # Load and filter drugs
    drugs = load_drugs_data()
    filtered_drugs = filter_drugs(drugs, year, semester, genre)
    current_drug = filtered_drugs[0] if filtered_drugs else drugs[0]
    
    # Now Playing Section
    st.markdown(f"""
    <div class="now-playing">
        <div class="drug-info">
            <div class="drug-name">{current_drug['name']}</div>
            <div class="drug-details">
                <span class="drug-detail-item">{current_drug['category']}</span>
                <span class="drug-detail-item">{current_drug['year']} - {current_drug['semester']}</span>
                <span class="drug-detail-item">{current_drug['genre']} Genre</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Audio Player Section - Separate from other HTML to ensure proper rendering
    st.markdown("""
    <div class="audio-player">
        <div class="player-controls">
            <button class="play-btn" onclick="togglePlay()">▶️</button>
            <div class="progress-bar" onclick="seekAudio(event)">
                <div class="progress-fill" style="width: 35%;"></div>
            </div>
            <span class="time-display">1:23 / 3:45</span>
        </div>
        <div class="volume-control">
            <span>🔊</span>
            <input type="range" class="volume-slider" min="0" max="100" value="70" onchange="setVolume(this.value)">
        </div>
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
        const modal = document.createElement('div');
        modal.style.cssText = `
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0, 0, 0, 0.8);
            display: flex;
            justify-content: center;
            align-items: center;
            z-index: 10000;
        `;
        
        const card = document.createElement('div');
        card.style.cssText = `
            background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 50%, #E5748F 100%);
            border-radius: 20px;
            padding: 2rem;
            max-width: 500px;
            width: 90%;
            text-align: center;
            color: #333;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
            border: 3px solid #99EDCC;
        `;
        
        card.innerHTML = `
            <h2 style="color: #2d5a3d; margin-bottom: 1rem; font-size: 2rem;">${title}</h2>
            <h3 style="color: #E5748F; margin-bottom: 1.5rem; font-size: 1.5rem;">${term}</h3>
            <p style="font-size: 1.2rem; line-height: 1.6; margin-bottom: 2rem;">${description}</p>
            <button onclick="this.parentElement.parentElement.remove()" style="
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
                Close Flashcard
            </button>
        `;
        
        modal.appendChild(card);
        document.body.appendChild(modal);
        
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.remove();
            }
        });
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
        # Highlight the main drug name
        text = text.replace(drug_name, f'<span class="highlight">{drug_name}</span>')
        text = text.replace(generic_name, f'<span class="highlight">{generic_name}</span>')
        
        # Make brand names hyperlinkable with flashcard functionality
        for brand in brands:
            text = text.replace(brand, f'<a href="#" class="drug-link" onclick="showFlashcard(\'{brand}\', \'Brand Name\', \'A commercial name for a drug\')">{brand}</a>')
        
        # Make entire drug class names hyperlinkable (not just parts)
        drug_classes = {
            'ACE inhibitor': ('ACE inhibitor', 'ACE Inhibitor', 'Angiotensin-Converting Enzyme inhibitor - treats high blood pressure and heart failure'),
            'beta blocker': ('beta blocker', 'Beta Blocker', 'Blocks beta-adrenergic receptors - treats high blood pressure and heart conditions'),
            'enzyme inhibitor': ('enzyme inhibitor', 'Enzyme Inhibitor', 'A substance that slows down or stops the action of an enzyme'),
            'receptor blocker': ('receptor blocker', 'Receptor Blocker', 'A drug that blocks specific receptors in the body'),
            'NSAIDs': ('NSAIDs', 'Non-Steroidal Anti-Inflammatory Drugs', 'Pain relievers that reduce inflammation and fever (e.g., ibuprofen, naproxen)')
        }
        
        # Make common drug prefixes/suffixes hyperlinkable
        prefixes_suffixes = {
            'pril': ('pril', 'ACE Inhibitor Suffix', 'Drugs ending in -pril are ACE inhibitors (e.g., lisinopril, enalapril)'),
            'olol': ('olol', 'Beta Blocker Suffix', 'Drugs ending in -olol are beta blockers (e.g., metoprolol, propranolol)')
        }
        
        # Process drug classes first (longer phrases)
        for drug_class, (display, title, description) in drug_classes.items():
            text = text.replace(drug_class, f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{title}\', \'{description}\')">{drug_class}</a>')
        
        # Then process individual terms
        for prefix_suffix, (display, title, description) in prefixes_suffixes.items():
            text = text.replace(prefix_suffix, f'<a href="#" class="drug-link" onclick="showFlashcard(\'{display}\', \'{title}\', \'{description}\')">{prefix_suffix}</a>')
        
        return text
    
    # Lyrics Section - Clean and simple
    st.markdown("### 📝 Lyrics")
    
    # Verse 1
    st.markdown("**Verse 1:**")
    verse1_html = create_drug_links(lyrics['verse1'], current_drug['name'], current_drug['generic'], current_drug['brands'])
    st.markdown(verse1_html, unsafe_allow_html=True)
    
    # Chorus
    st.markdown("**Chorus:**")
    chorus_html = create_drug_links(lyrics['chorus'], current_drug['name'], current_drug['generic'], current_drug['brands'])
    st.markdown(chorus_html, unsafe_allow_html=True)
    
    # Verse 2
    st.markdown("**Verse 2:**")
    verse2_html = create_drug_links(lyrics['verse2'], current_drug['name'], current_drug['generic'], current_drug['brands'])
    st.markdown(verse2_html, unsafe_allow_html=True)
    
    # Chorus Repeat
    st.markdown("**Chorus (Repeat):**")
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
