import requests
from crewai.tools import tool

@tool("Live Regional Weather Tool")
def get_weather_forecast(city: str) -> str:
    """
    Fetches the current weather and 5-day precipitation/temperature forecast 
    for a given city or district using the Open-Meteo API.
    """
    try:
        # Step 1: Geocode the city name to latitude & longitude
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_res = requests.get(geo_url, timeout=10).json()
        
        if not geo_res.get("results"):
            return f"Could not find coordinates for '{city}'. Proceed with general seasonal assumptions."
        
        lat = geo_res["results"][0]["latitude"]
        lon = geo_res["results"][0]["longitude"]
        resolved_name = geo_res["results"][0]["name"]

        # Step 2: Fetch 5-day daily forecast
        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
            f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max"
            f"&timezone=auto&forecast_days=5"
        )
        w_res = requests.get(weather_url, timeout=10).json()
        daily = w_res.get("daily", {})

        report = [f"5-Day Weather Forecast for {resolved_name} (Lat: {lat}, Lon: {lon}):"]
        for i in range(len(daily.get("time", []))):
            date = daily["time"][i]
            t_max = daily["temperature_2m_max"][i]
            t_min = daily["temperature_2m_min"][i]
            rain = daily["precipitation_sum"][i]
            prob = daily["precipitation_probability_max"][i]
            report.append(f"- {date}: Max {t_max}°C, Min {t_min}°C, Rain: {rain}mm (Prob: {prob}%)")
            
        return "\n".join(report)
    except Exception as e:
        return f"Weather API error: {str(e)}"


@tool("Soil Nutrient & pH Analyzer Tool")
def analyze_soil_metrics(nitrogen: float, phosphorus: float, potassium: float, ph: float) -> str:
    """
    Evaluates soil N, P, K (in kg/ha) and pH levels against standard agronomic thresholds 
    and returns nutrient deficiencies and pH classification.
    """
    # Standard Indian Council of Agricultural Research (ICAR) thresholds
    n_status = "Low" if nitrogen < 280 else ("Medium" if nitrogen <= 560 else "High")
    p_status = "Low" if phosphorus < 10 else ("Medium" if phosphorus <= 25 else "High")
    k_status = "Low" if potassium < 110 else ("Medium" if potassium <= 280 else "High")

    if ph < 6.0:
        ph_status = "Acidic (Consider agricultural lime application)"
    elif ph <= 7.5:
        ph_status = "Neutral / Optimal for most crops"
    else:
        ph_status = "Alkaline (Consider gypsum or organic compost)"

    return (
        f"Soil Diagnostic Summary:\n"
        f"- Nitrogen (N): {nitrogen} kg/ha -> {n_status}\n"
        f"- Phosphorus (P): {phosphorus} kg/ha -> {p_status}\n"
        f"- Potassium (K): {potassium} kg/ha -> {k_status}\n"
        f"- Soil pH: {ph} -> {ph_status}"
    )