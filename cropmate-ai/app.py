import streamlit as st
from src.crew import run_cropmate_crew

st.set_page_config(page_title="CropMate AI", page_icon="🌱", layout="wide")

st.title("🌱 CropMate AI: Multi-Agent Agricultural Advisory System")
st.markdown("Powered by **CrewAI** | Soil Diagnostics • Live Weather Intelligence • Actionable Farm Planning")

with st.sidebar:
    st.header("📋 Farm & Soil Parameters")
    region = st.text_input("District / City", value="Nizamabad")
    season = st.selectbox("Cropping Season", ["Kharif (Monsoon)", "Rabi (Winter)", "Zaid (Summer)"])
    soil_type = st.selectbox("Soil Type", ["Black Cotton Soil (Regur)", "Red Sandy Loam", "Alluvial Soil", "Clay Loam"])
    
    st.subheader("Soil Health Card Values")
    nitrogen = st.number_input("Nitrogen - N (kg/ha)", min_value=0.0, max_value=1000.0, value=210.0)
    phosphorus = st.number_input("Phosphorus - P (kg/ha)", min_value=0.0, max_value=200.0, value=18.0)
    potassium = st.number_input("Potassium - K (kg/ha)", min_value=0.0, max_value=1000.0, value=240.0)
    ph = st.slider("Soil pH", min_value=4.0, max_value=9.5, value=7.2, step=0.1)

    generate_btn = st.button("🚀 Generate Advisory Plan", type="primary", use_container_width=True)

if generate_btn:
    inputs = {
        "region": region,
        "season": season,
        "soil_type": soil_type,
        "nitrogen": nitrogen,
        "phosphorus": phosphorus,
        "potassium": potassium,
        "ph": ph
    }
    
    with st.status("🤖 CrewAI Agents Collaborating...", expanded=True) as status:
        st.write("🔬 **Soil & Agronomy Specialist** is evaluating NPK & pH thresholds...")
        st.write("🌦️ **Agro-Meteorologist** is fetching live 5-day regional weather data...")
        st.write("📋 **Lead Farm Extension Advisor** is synthesizing your 7-day action plan...")
        
        try:
            report = run_cropmate_crew(inputs)
            status.update(label="✅ Advisory Generated Successfully!", state="complete", expanded=False)
            
            st.markdown("---")
            st.markdown(report)
            
            st.download_button(
                label="📥 Download Advisory Report (.md)",
                data=report,
                file_name=f"CropMate_Advisory_{region}.md",
                mime="text/markdown"
            )
        except Exception as e:
            status.update(label="❌ Execution Error", state="error")
            st.error(f"Error running CrewAI: {e}")
else:
    st.info("👈 Enter your regional soil parameters in the sidebar and click **Generate Advisory Plan** to launch the multi-agent crew.")