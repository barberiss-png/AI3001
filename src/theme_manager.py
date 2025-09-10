"""
Theme management module for AI 300 Pharmacy Study App
Handles light/dark mode switching and theme configuration
"""

import streamlit as st
from typing import Dict, Any

def get_theme_config() -> Dict[str, Any]:
    """
    Get current theme configuration from session state
    
    Returns:
        Dictionary containing theme configuration
    """
    if 'theme_mode' not in st.session_state:
        st.session_state.theme_mode = 'dark'  # Default to dark mode
    
    return {
        'mode': st.session_state.theme_mode,
        'is_dark': st.session_state.theme_mode == 'dark'
    }

def render_theme_toggle():
    """
    Render the theme toggle button in the sidebar
    """
    with st.sidebar:
        st.markdown("---")
        st.markdown("### 🎨 Theme")
        
        current_theme = get_theme_config()
        
        if st.button(
            f"🌙 Dark Mode" if current_theme['is_dark'] else "☀️ Light Mode",
            use_container_width=True
        ):
            # Toggle theme
            st.session_state.theme_mode = 'light' if current_theme['is_dark'] else 'dark'
            st.rerun()

def get_theme_css() -> str:
    """
    Get CSS based on current theme
    
    Returns:
        CSS string for the current theme
    """
    theme_config = get_theme_config()
    
    if theme_config['is_dark']:
        return """
        <style>
            .stApp {
                background-color: #000000;
            }
            
            .main-container {
                background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 50%, #E5748F 100%);
                min-height: 100vh;
                padding: 20px;
            }
            
            .main-header {
                text-align: center;
                background: linear-gradient(135deg, #FBD1DB 0%, #ED9AAE 50%, #E5748F 100%);
                padding: 2rem;
                border-radius: 20px;
                margin-bottom: 2rem;
                color: black;
                text-shadow: 2px 2px 4px rgba(255,255,255,0.3);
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
                background: white;
                border-radius: 15px;
                padding: 1.5rem;
                text-align: center;
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
                flex: 1;
                transition: transform 0.3s ease;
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
        </style>
        """
    else:
        return """
        <style>
            .stApp {
                background-color: #FFFFFF;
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
            
            .stat-card {
                background: #FFFFFF;
                border-radius: 15px;
                padding: 1.5rem;
                text-align: center;
                box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
                flex: 1;
                transition: transform 0.3s ease;
                border: 2px solid #E5748F;
                color: #333;
            }
            
            .stat-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 12px 35px rgba(0, 0, 0, 0.2);
            }
            
            .now-playing {
                background: linear-gradient(135deg, #99EDCC 0%, #47D69D 100%);
                border-radius: 15px;
                padding: 2rem;
                margin: 2rem 0;
                color: #333;
                border: 2px solid #E5748F;
            }
            
            .lyrics-section {
                background: #F8F9FA;
                border-radius: 10px;
                padding: 2rem;
                margin: 2rem 0;
                max-height: 400px;
                overflow-y: auto;
                border: 2px solid #99EDCC;
            }
            
            .lyrics-title {
                font-size: 1.5rem;
                font-weight: bold;
                color: #E5748F;
                margin-bottom: 1rem;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }
            
            .lyrics-content {
                line-height: 1.8;
                color: #333;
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
        </style>
        """
