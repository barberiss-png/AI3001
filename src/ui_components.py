"""
UI Components module for AI 300 Pharmacy Study App
Handles reusable UI components and layouts
"""

import streamlit as st
from typing import List, Dict, Any

def render_header():
    """
    Render the main header section
    """
    st.title("🎵 AI 300")
    st.markdown("**Learn the Top 300 Drugs Through Music**")
    st.caption("Created and developed by Sophia Barberis and Natalie Ayala Yglesias")
    st.divider()

def render_sidebar_filters():
    """
    Render the sidebar filters - simplified approach
    """
    st.sidebar.header("Filters")
    
    # Year filter
    year = st.sidebar.selectbox(
        "Pharmacy Year",
        ["All Years", "P1 - First Year", "P2 - Second Year", "P3 - Third Year", "P4 - Fourth Year"],
        index=2
    )
    
    # Semester filter
    semester = st.sidebar.selectbox(
        "Semester",
        ["All Semesters", "Fall", "Spring"],
        index=1
    )
    
    # Genre filter
    genre = st.sidebar.selectbox(
        "Music Genre",
        ["All Genres", "Pop", "Rock", "R&B", "Hip-Hop", "Country", "Electronic", "Classical", "Jazz", "Folk"],
        index=0
    )
    
    return year, semester, genre

def render_stats_section():
    """
    Render the statistics section
    """
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Songs Played", "42")
    
    with col2:
        st.metric("Drugs Studied", "156")
    
    with col3:
        st.metric("Completion", "78%")
    
    with col4:
        st.metric("Study Time", "3.5h")

def render_now_playing_section(current_drug: Dict[str, Any]):
    """
    Render the now playing section
    
    Args:
        current_drug: Dictionary containing current drug information
    """
    st.markdown("### 🎵 Now Playing")
    
    with st.container():
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.markdown(f"**{current_drug['name']}**")
            st.markdown(f"*Generic: {current_drug['generic']}*")
            st.markdown(f"**Brands:** {', '.join(current_drug['brands'])}")
            
            # Drug details
            detail_col1, detail_col2, detail_col3 = st.columns(3)
            with detail_col1:
                st.markdown(f"**Category:** {current_drug['category']}")
            with detail_col2:
                st.markdown(f"**Year:** {current_drug['year']} - {current_drug['semester']}")
            with detail_col3:
                st.markdown(f"**Genre:** {current_drug['genre']}")
        
        with col2:
            # Audio player simulation
            st.markdown("**🎵 Audio Player**")
            if st.button("▶️ Play", use_container_width=True):
                st.success("🎵 Playing: " + current_drug['name'])
            
            # Progress bar
            progress = st.progress(0.35)
            st.caption("1:23 / 3:45")
            
            # Volume control
            volume = st.slider("🔊 Volume", 0, 100, 70)
            st.caption(f"Volume: {volume}%")

def render_lyrics_section(current_drug: Dict[str, Any]):
    """
    Render the lyrics section with highlighted drug names
    
    Args:
        current_drug: Dictionary containing current drug information
    """
    st.markdown("### 📝 Lyrics")
    
    lyrics = current_drug['lyrics']
    
    # Function to create clickable drug parts using Streamlit
    def create_drug_links_streamlit(text, drug_name, generic_name, brands):
        # Highlight the main drug name
        text = text.replace(drug_name, f'**{drug_name}**')
        text = text.replace(generic_name, f'**{generic_name}**')
        
        # Make brand names clickable (using st.button in a different way)
        for brand in brands:
            text = text.replace(brand, f'`{brand}`')
        
        # Make common drug prefixes/suffixes clickable
        prefixes_suffixes = ['ACE', 'inhibitor', 'beta', 'blocker', 'pril', 'olol']
        for prefix_suffix in prefixes_suffixes:
            text = text.replace(prefix_suffix, f'`{prefix_suffix}`')
        
        return text
    
    # Display lyrics in expandable sections
    with st.expander("🎵 Verse 1", expanded=True):
        st.markdown(create_drug_links_streamlit(lyrics['verse1'], current_drug['name'], current_drug['generic'], current_drug['brands']))
    
    with st.expander("🎶 Chorus", expanded=True):
        st.markdown(create_drug_links_streamlit(lyrics['chorus'], current_drug['name'], current_drug['generic'], current_drug['brands']))
    
    with st.expander("🎵 Verse 2", expanded=True):
        st.markdown(create_drug_links_streamlit(lyrics['verse2'], current_drug['name'], current_drug['generic'], current_drug['brands']))
    
    with st.expander("🎶 Chorus (Repeat)", expanded=True):
        st.markdown(create_drug_links_streamlit(lyrics['chorus'], current_drug['name'], current_drug['generic'], current_drug['brands']))

def render_study_modes():
    """
    Render the study modes section
    """
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("📝 Quiz Mode", use_container_width=True):
            st.info("Starting Quiz Mode! This feature will be implemented in the full application.")
    
    with col2:
        if st.button("🃏 Flashcards", use_container_width=True):
            st.info("Starting Flashcards! This feature will be implemented in the full application.")
