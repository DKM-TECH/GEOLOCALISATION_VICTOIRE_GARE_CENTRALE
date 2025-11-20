from geopy.geocoders import Nominatim
import requests
import folium

# On définit manuellement les coordonnées
locations = {
    "RondPoint_Victoire": {"lat": -4.338, "lon": 15.306},  # à peu près
    "Gare_Centrale": {"lat": -4.3006, "lon": 15.3190}
}

# Récupérer l'altitude
def get_elevation(lat, lon):
    url = "https://api.open-elevation.com/api/v1/lookup"
    r = requests.get(url, params={"locations": f"{lat},{lon}"}, timeout=10)
    r.raise_for_status()
    data = r.json()
    return data["results"][0]["elevation"]

for name, info in locations.items():
    elev = get_elevation(info["lat"], info["lon"])
    info["elevation"] = elev
    print(f"{name}: lat={info['lat']}, lon={info['lon']}, elevation={elev} m")

# Créer carte
center_lat = sum(info["lat"] for info in locations.values()) / len(locations)
center_lon = sum(info["lon"] for info in locations.values()) / len(locations)
m = folium.Map(location=[center_lat, center_lon], zoom_start=14)

# Ajouter marqueurs
for name, info in locations.items():
    popup = (f"{name.replace('_',' ')}<br>"
             f"Lat : {info['lat']:.6f}<br>"
             f"Lon : {info['lon']:.6f}<br>"
             f"Alt : {info['elevation']} m")
    folium.Marker([info["lat"], info["lon"]], popup=popup, tooltip=name).add_to(m)

# Ligne entre les points
pts = [[info["lat"], info["lon"]] for info in locations.values()]
folium.PolyLine(pts, weight=3, opacity=0.7).add_to(m)

m.save("kinshasa_map_manual.html")
print("Carte générée : kinshasa_map_manual.html")
