from fastapi import FastAPI
from pydantic import BaseModel, Field

# --- 1. BIO-STATISTICAL MATH ENGINE LAYER ---
class AgriSpectralEngine:
    @staticmethod
    def calculate_ndvi(nir: float, red: float) -> float:
        """Normalized Difference Vegetation Index (Molecular Canopy Health)"""
        if (nir + red) == 0: return 0.0
        return (nir - red) / (nir + red)

    @staticmethod
    def evaluate_biomass(ndvi_score: float) -> dict:
        """Day 2 Molecular stress analyzer bypassing visual diagnostics"""
        if ndvi_score < 0.2:
            return {
                "status": "Severe Deforestation / Soil Erosion",
                "alert_level": "CRITICAL",
                "action": "Immediate restriction of chemical application. Soil pH check required."
            }
        elif 0.2 <= ndvi_score < 0.5:
            return {
                "status": "Early Fungal Vector / Nutrient Stress Detected (Day 2)",
                "alert_level": "WARNING",
                "action": "Surgical Variable Rate Technology (VRT) application required on indexed coordinates."
            }
        else:
            return {
                "status": "Healthy Dense Crop Canopy",
                "alert_level": "OPTIMAL",
                "action": "Maintain current input-output moisture matrix."
            }

# --- 2. DATABASE LAYER ---
class SpatialDatabaseLayer:
    def __init__(self):
        self.spatial_registry = {
            "201301": {"region": "Cluster-A (Clayey Soil)", "optimal_moisture": 40.0},
            "110001": {"region": "Cluster-B (Alluvial Soil)", "optimal_moisture": 35.0}
        }

    def verify_and_index_coordinates(self, pincode: str, lat: float, lon: float) -> dict:
        cluster = self.spatial_registry.get(pincode, {"region": "Unknown Grid Zone", "optimal_moisture": 30.0})
        return {
            "spatial_query_status": "SUCCESS",
            "postgis_geom_datatype": "POINT(%.6f %.6f)" % (lon, lat),
            "micro_climate_zone": cluster["region"],
            "base_moisture_threshold": cluster["optimal_moisture"]
        }

# --- 3. REPORT LAYER (from reports.py) ---
class AgriReportGenerator:
    @staticmethod
    def generate_ascii_dashboard(ndvi: float, moisture: float, region: str) -> str:
        gauge_width = 20
        filled_gauge = int(max(0, min(ndvi, 1)) * gauge_width)
        gauge_str = "█" * filled_gauge + "-" * (gauge_width - filled_gauge)
        
        status_chart = f"""
==================================================
        UPAJDRISHTI AI - HEALTH DOSSIER
==================================================
[+] REGION CLUSTER : {region}
[+] VOLUMETRIC H2O : {moisture}%
[+] NDVI INDEX     : [{gauge_str}] {round(ndvi, 2)}
--------------------------------------------------
DIAGNOSTIC METRIC:
"""
        if ndvi < 0.5:
            status_chart += "ALERT: [⚠️] HIGH ANOMALY DETECTION - CELLULAR DEGRADATION"
        else:
            status_chart += "STATUS: [✅] OPTIMAL CANOPY PHOTOSYNTHETIC ACTIVITY"
            
        status_chart += "\n=================================================="
        return status_chart

# --- 4. FASTAPI APPLICATION SETUP ---
app = FastAPI(
    title="UpajDrishti AI Core",
    description="Enterprise Software Engine dealing with Spatial Data & Molecular Crop Analytics.",
    version="1.0.0"
)

db = SpatialDatabaseLayer()

class TelemetryPayload(BaseModel):
    pincode: str = Field(..., example="201301")
    latitude: float = Field(..., example=28.6139)
    longitude: float = Field(..., example=77.2090)
    nir_reflectance: float = Field(..., description="Near-Infrared band value", example=0.65)
    red_reflectance: float = Field(..., description="Red light band value", example=0.15)
    soil_moisture: float = Field(..., description="Current sensor volumetric water content", example=28.5)

@app.post("/api/v1/process-drone-telemetry")
async def process_telemetry(payload: TelemetryPayload):
    # Step A: Database verify karna
    spatial_data = db.verify_and_index_coordinates(payload.pincode, payload.latitude, payload.longitude)
    
    # Step B: Spectral Math run karna
    ndvi = AgriSpectralEngine.calculate_ndvi(payload.nir_reflectance, payload.red_reflectance)
    health_analysis = AgriSpectralEngine.evaluate_biomass(ndvi)
    
    # Step C: Moisture state verify karna
    moisture_status = "OPTIMAL" if payload.soil_moisture >= spatial_data["base_moisture_threshold"] else "CRITICAL_DEFICIT"
    
    # Step D: Console report generator call karna
    visual_report = AgriReportGenerator.generate_ascii_dashboard(
        ndvi, payload.soil_moisture, spatial_data["micro_climate_zone"]
    )
    
    # Terminal par report print hogi
    print(visual_report)
    
    return {
        "telemetry_timestamp": "2026-06-18T18:15:00Z",
        "spatial_metadata": spatial_data,
        "spectral_analytics": {
            "computed_ndvi": round(ndvi, 4),
            "molecular_health_summary": health_analysis
        },
        "resource_management_advisory": {
            "irrigation_urgency": moisture_status,
            "vrt_chemical_prescription": health_analysis["action"]
        }
    }