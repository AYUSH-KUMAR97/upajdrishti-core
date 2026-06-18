class AgriReportGenerator:
    @staticmethod
    def generate_ascii_dashboard(ndvi: float, moisture: float, region: str) -> str:
        """Generates a clean visual layout for quick terminal/log auditing"""
        # Graphic representation of crop health status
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