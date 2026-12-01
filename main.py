from pyscript import document

# Dictionary containing weather instruments
weather_instruments = {
    "Thermometer": ("Measures Air Temperature", "Uses Degrees Celsius (°C)", "Measures how hot or cold the air is."),
    "Barometer": ("Measures Atmospheric Pressure", "Uses Hectopascals (hPa)", "Measures air pressure to help monitor weather changes."),
    "Anemometer": ("Measures Wind Speed", "Uses Kilometers per hour (km/h)", "Measures how fast the wind is blowing."),
    "Hygrometer": ("Measures Relative Humidity", "Uses Percentage (%)", "Measures the amount of moisture in the air."),
    "Rain Gauge": ("Measures Rainfall", "Uses Millimeters (mm)", "Measures the amount of rainfall in an area."),
    "Wind Vane": ("Measures Wind Direction", "Uses Cardinal Directions", "Identifies the direction from which the wind is blowing."),
    "Weather Balloon": ("Measures Atmospheric Conditions", "Uses Various Instruments", "Collects atmospheric data at different altitudes."),
    "Pyranometer": ("Measures Solar Radiation", "Uses Watts per square meter (W/m²)", "Measures incoming solar radiation.")
}


# Function to search for an instrument
def check_instrument(event):

    # Get the instrument name entered by the user
    Instrument1 = document.getElementById("Instrument1").value
    Instrument1 = Instrument1.strip().title()

    # Check whether the instrument exists
    found = Instrument1 in weather_instruments

    # Retrieve instrument information from the dictionary
    result = weather_instruments.get(
        Instrument1, ("Instrument not found", "-", "-")
    )

    # Dictionary containing possible messages
    messages = {
        True: (
            f"<strong>Instrument:</strong> {Instrument1}<br>"
            f"<strong>Description:</strong> {result[0]}<br>"
            f"<strong>Unit:</strong> {result[1]}<br>"
            f"<strong>Use:</strong> {result[2]}"
        ),
        False: "Instrument not found in the weather instruments list."
    }

    # Display the appropriate message
    document.getElementById("result").innerHTML = messages[found]