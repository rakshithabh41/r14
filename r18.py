import streamlit as st
import pandas as pd
from datetime import datetime

# --- 1. COMMAND CONFIG ---
st.set_page_config(page_title="iDEX Tactical Hub 2026", layout="wide", page_icon="🛡️")

# --- 2. ADVANCED AESTHETIC CSS ---
st.markdown("""
    <style>
    /* Main Background & Font */
    .stApp { background-color: #FFFFFF; color: #1E293B; font-family: 'Segoe UI', sans-serif; }

    /* Top Status Bar (HUD) */
    .status-bar {
        background: linear-gradient(90deg, #1E40AF 0%, #1E3A8A 100%);
        color: white; padding: 12px 30px;
        display: flex; justify-content: space-between;
        font-family: 'Courier New', monospace; font-weight: bold;
        border-radius: 0 0 20px 20px; margin-top: -60px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }

    /* Subsector Cards */
    .subsector-box {
        background: #F8FAFC; border: 1px solid #E2E8F0;
        padding: 20px; border-radius: 15px; border-left: 6px solid #EF4444;
        margin-bottom: 15px; transition: transform 0.2s, box-shadow 0.2s;
        min-height: 140px;
    }
    .subsector-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.05);
        background: #F1F5F9;
    }

    /* Titles */
    .hud-title { 
        color: #1E40AF; font-size: 42px; font-weight: 900; 
        letter-spacing: -1.5px; margin-bottom: 5px;
    }
    .sector-tag {
        background: #DBEAFE; color: #1E40AF;
        padding: 4px 10px; border-radius: 20px; font-size: 11px;
        font-weight: bold; text-transform: uppercase;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. TOP LIVE STATUS BAR ---
st.markdown(f"""
    <div class="status-bar">
        <span>● SYSTEM: ACTIVE</span>
        <span>LAT: 28.61° N | LON: 77.20° E</span>
        <span>MISSION CLOCK: {datetime.now().strftime('%H:%M:%S')}</span>
        <span>SECURITY: UNCLASSIFIED</span>
    </div>
""", unsafe_allow_html=True)

# --- 4. SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("https://images.seeklogo.com/logo-png/25/3/government-of-india-logo-png_seeklogo-254007.png", width=90)
    st.title("RADAR CONTROLS")

    # Navigator View
    nav_mode = st.radio("Primary Navigator View:", [
        "Defence Manufacturing",
        "Commercial Aviation",
        "Space Technology",
        "MRO Services"
    ])

    st.divider()
    st.info(f"Viewing specialized sub-sectors for **{nav_mode}**.")

# --- 5. GEOGRAPHICAL RADAR (AESTHETIC MAP) ---
st.markdown('<h1 class="hud-title">GEOSPATIAL INNOVATION RADAR</h1>', unsafe_allow_html=True)

# Data for Hubs
map_data = pd.DataFrame({
    'lat': [28.61, 19.07, 12.97, 17.38, 13.08, 26.84, 11.01, 23.25, 22.57, 15.29],
    'lon': [77.23, 72.87, 77.59, 78.48, 80.27, 80.94, 76.95, 77.41, 88.36, 73.98],
    'Hub': ['Delhi HQ', 'Mumbai Naval', 'Bengaluru Aero', 'Hyd AI/Missile', 'Chennai Shipyard', 'Lucknow Corridor',
            'Coimbatore Node', 'Bhopal Logistics', 'Kolkata Node', 'Goa Shipyard'],
    'Active_Projects': [120, 95, 210, 140, 60, 45, 30, 25, 40, 50]
})

col_map, col_metrics = st.columns([2, 1])

with col_map:
    # Plotting using streamlit's native map with dynamic sizing
    st.map(map_data, latitude='lat', longitude='lon', size='Active_Projects', color='#EF4444')

with col_metrics:
    st.write("### 📊 Hub Vital Signs")
    st.metric("Top Node", "Bengaluru", "210 Projects")
    st.metric("Growth Rate", "15.3% YoY", "Budget 2026")
    st.write("**Recent Activity:**")
    st.caption("● Operation Sindoor Modernization Push")
    st.caption("● UP Defence Corridor Phase 2 Live")
    st.caption("● TN Corridor MSME integration peak")

st.divider()

# --- 6. SUB-SECTOR DIRECTORY ---
st.subheader("🛠️ Tactical Sub-Sector Repository")

# All 10 Sectors based on your request
subsectors = [
    {"name": "Land Systems",
     "desc": "Armored vehicles (T-90, Arjun), Artillery guns (ATAGS, Dhanush), and Infantry combat systems."},
    {"name": "Naval Systems",
     "desc": "Submarines (Project 75I), Destroyers, and Autonomous Underwater Vehicles (AUVs)."},
    {"name": "Air Systems", "desc": "Fighter jets (Tejas Mk1A), Helicopters (Prachand, LCH), and Aero-engines."},
    {"name": "Missiles & Ammo",
     "desc": "Surface-to-Air missiles (Akash), Cruise missiles (BrahMos), and Smart munitions."},
    {"name": "Electronic Warfare", "desc": "Radars (Uttam AESA), Sonars, Communication jammers, and Avionics suites."},
    {"name": "Unmanned Systems",
     "desc": "Tactical UAVs, Kamikaze drones (Nagastra), and Drone-swarms (Project Varuna)."},
    {"name": "Space Defence", "desc": "Space-Based Surveillance (SBS Phase 3), Mil-Satcom, and tactical satellites."},
    {"name": "Cyber Security",
     "desc": "Military-grade encryption (Abhed), AI-threat detection, and Secure Data Links."},
    {"name": "Advanced Materials", "desc": "Quantum materials, GaN Semiconductors, and Aerospace-grade composites."},
    {"name": "Soldier Modernization", "desc": "Night vision, Advanced Body Armor, and Smart wearable combat tech."}
]

# Displaying in an aesthetic grid
cols = st.columns(2)
for i, sub in enumerate(subsectors):
    with cols[i % 2]:
        st.markdown(f"""
            <div class="subsector-box">
                <span class="sector-tag">{nav_mode}</span>
                <div style="font-weight:900; color:#1E40AF; font-size:20px; margin-top:10px;">{sub['name']}</div>
                <div style="font-size:14px; color:#475569; margin-top:8px; line-height:1.5;">{sub['desc']}</div>
            </div>
        """, unsafe_allow_html=True)

# --- 7. FOOTER ---
st.divider()
st.caption("iDEX Strategic Hub Interface | Ministry of Defence 2026 | Built for Pycharm Development Environment")