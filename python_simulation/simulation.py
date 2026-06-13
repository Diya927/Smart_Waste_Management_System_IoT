import os
import time
import csv
import requests  # This module sends your data over the internet to ThingSpeak
from datetime import datetime

# ==========================================================
# 🔌 CLOUD CONFIGURATION & SETTINGS
# ==========================================================
# TODO: Paste your copied ThingSpeak Write API Key between the quotes below!
THINGSPEAK_WRITE_API_KEY = "PLACEHOLDER_THINGSPEAK_WRITE_API_KEY"

BIN_HEIGHT_CM = 30.0   
ALERT_LEVEL_PCT = 80.0  

os.makedirs("data", exist_ok=True)
CSV_FILE_PATH = "data/bin_metrics_log.csv"

def send_data_to_thingspeak(distance, percentage, status_code):
    """Sends the virtual sensor parameters directly to the ThingSpeak Cloud Platform."""
    url = "https://api.thingspeak.com/update"
    payload = {
        "api_key": THINGSPEAK_WRITE_API_KEY,
        "field1": distance,
        "field2": percentage,
        "field3": status_code  # ThingSpeak charts read numbers easier: 0=Empty, 1=Half, 2=Full
    }
    try:
        # Pushing the request over the internet
        response = requests.get(url, params=payload, timeout=5)
        if response.text != "0":
            print(f" -> 🌐 Cloud Update: Success! Data published to live dashboard.")
        else:
            print(" -> ⚠️ Cloud Update: Failed. Check your Write API Key.")
    except Exception as e:
        print(f" -> 🌐 Cloud Update: Offline. (Error: {e})")

def run_sensor_math(distance_from_top_cm):
    if distance_from_top_cm > BIN_HEIGHT_CM: distance_from_top_cm = BIN_HEIGHT_CM
    if distance_from_top_cm < 0: distance_from_top_cm = 0.0

    fill_percentage = ((BIN_HEIGHT_CM - distance_from_top_cm) / BIN_HEIGHT_CM) * 100.0

    if fill_percentage >= ALERT_LEVEL_PCT:
        status = "FULL"
        status_code = 2
        alert = "ACTIVE (Needs Pickup!)"
    elif fill_percentage >= 40.0:
        status = "HALF-FULL"
        status_code = 1
        alert = "CLEAR"
    else:
        status = "EMPTY"
        status_code = 0
        alert = "CLEAR"

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "distance_cm": round(distance_from_top_cm, 2),
        "fill_percentage": round(fill_percentage, 1),
        "status": status,
        "status_code": status_code,
        "alert": alert
    }

if __name__ == "__main__":
    print("==============================================")
    print("VIRTUAL SMART BIN SIMULATOR: CONNECTING TO CLOUD")
    print("==============================================\n")

    # Let's run a live fill cycle simulation
    simulated_distances = [28.0, 20.0, 15.0, 8.0, 3.5] 

    for current_distance in simulated_distances:
        reading = run_sensor_math(current_distance)
        
        print(f"[{reading['timestamp']}] Sensor Reading: Trash is {reading['distance_cm']} cm away from the lid.")
        print(f" -> Bin Fill Level: {reading['fill_percentage']}% ({reading['status']})")
        
        # 1. Update the local file system log
        with open(CSV_FILE_PATH, mode="a", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["timestamp", "distance_cm", "fill_percentage", "status", "alert"])
            if os.path.getsize(CSV_FILE_PATH) == 0:
                writer.writeheader()
            writer.writerow({k: v for k, v in reading.items() if k != "status_code"})

        # 2. Update the cloud platform dashboard over the internet
        send_data_to_thingspeak(reading["distance_cm"], reading["fill_percentage"], reading["status_code"])
        print("-" * 50)
        
        # Free ThingSpeak tier requires a 15-second delay between updates
        print("Waiting 15 seconds for next cloud refresh channel sync...")
        time.sleep(15)

    print("\nSimulation complete! Open your ThingSpeak Channel 'Private View' tab to see your charts auto-update live!")