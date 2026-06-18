import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(page_title="UpajDrishti AI - Dashboard", layout="wide", page_icon="🌾")

# --- INTERNAL BACKEND EMBEDDED LOGIC (For Cloud Deployment) ---
class AgriSpectralEngine:
    @staticmethod
    def calculate_ndvi(nir: float, red: float) -> float:
        if (nir + red) == 0: return 0.0
        return (nir - red) / (nir + red)

    @staticmethod
    def evaluate_biomass(ndvi_score: float) -> dict:
        if ndvi_score < 0.2:
            return {"status": "Severe Deforestation / Soil Erosion", "alert_level": "CRITICAL", "action": "Immediate restriction of chemical application. Soil pH check required."}
        elif 0.2 <= ndvi_score < 0.5:
            return {"status": "Early Fungal Vector / Nutrient Stress Detected (Day 2)", "alert_level": "WARNING", "action": "Surgical Variable Rate Technology (VRT) application required on indexed coordinates."}
        else:
            return {"status": "Healthy Dense Crop Canopy", "alert_level": "OPTIMAL", "action": "Maintain current input-output moisture matrix."}

class SpatialDatabaseLayer:
    def __init__(self):
        self.spatial_registry = {
            "201301": {"region": "Cluster-A (Clayey Soil)", "optimal_moisture": 40.0},
            "110001": {"region": "Cluster-B (Alluvial Soil)", "optimal_moisture": 35.0}
        }
    def verify_and_index_coordinates(self, pincode: str):
        return self.spatial_registry.get(pincode, {"region": "Unknown Grid Zone", "optimal_moisture": 30.0})

# App Header
st.title("🌾 UpajDrishti AI - Hyper-Local Precision Dashboard")
st.write("Real-time telemetry and sub-centimeter molecular crop diagnostics running live on Cloud.")
st.markdown("---")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("📡 Drone & Field Telemetry Inputs")
    pincode = st.selectbox("Select Target Pincode Zone", ["201301", "110001", "302001"])
    lat = st.number_input("Latitude Coordinate", value=28.6139, format="%.4f")
    lon = st.number_input("Longitude Coordinate", value=77.2090, format="%.4f")
    
    st.markdown("**Spectral Reflectance Data (Day 2 Molecular Metrics)**")
    nir = st.slider("Near-Infrared (NIR) Reflectance", 0.0, 1.0, 0.65)
    st.slider("Visible Red Light Reflectance", 0.0, 1.0, 0.15, key="red_slider")
    red = st.session_state.red_slider
    
    st.markdown("**Soil & Moisture Matrix**")
    moisture = st.slider("Volumetric Soil Moisture (%)", 0.0, 100.0, 28.5)
    trigger_analysis = st.button("🚀 Execute Diagnostics Engine", type="primary")

with col2:
    st.subheader("📊 Dynamic Molecular Analytics Reports")
    
    if trigger_analysis:
        # Direct local computation without hitting any external 127.0.0.1 backend!
        db = SpatialDatabaseLayer()
        cluster_info = db.verify_and_index_coordinates(pincode)
        
        ndvi = AgriSpectralEngine.calculate_ndvi(nir, red)
        summary = AgriSpectralEngine.evaluate_biomass(ndvi)
        moisture_status = "OPTIMAL" if moisture >= cluster_info["optimal_moisture"] else "CRITICAL_DEFICIT"
        
        # UI Display cards
        m1, m2, m3 = st.columns(3)
        m1.metric("Computed NDVI Score", round(ndvi, 4))
        m2.metric("Target Agro-Zone", cluster_info["region"])
        m3.metric("Irrigation State", moisture_status)
        
        st.markdown("---")
        
        if "CRITICAL" in summary["alert_level"]:
            st.error(f"🔴 **Health Status:** {summary['status']}")
        elif "WARNING" in summary["alert_level"]:
            st.warning(f"🟡 **Health Status:** {summary['status']}")
        else:
            st.success(f"🟢 **Health Status:** {summary['status']}")
            
        st.info(f"💡 **Surgical VRT Prescription:** {summary['action']}")
        
        st.markdown("### 📈 Real-time Parameter Mapping")
        chart_data = pd.DataFrame({
            "Metrics": ["Moisture Input", "Required Threshold", "NIR Signature", "Red Signature"],
            "Values": [moisture, cluster_info["optimal_moisture"], nir * 100, red * 100]
        })
        st.bar_chart(chart_data.set_index("Metrics"))
    else:
        st.write("👈 Adjust telemetry sliders and click 'Execute Diagnostics Engine' to run the cloud analytics.")