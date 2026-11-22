
from pyscript import document

# Dictionary containing non-metal elements
non_metals = {
    "H": ("Hydrogen", 1, 1.008),
    "He": ("Helium", 2, 4.0026),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "F": ("Fluorine", 9, 18.998),
    "Ne": ("Neon", 10, 20.180),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Cl": ("Chlorine", 17, 35.45),
    "Ar": ("Argon", 18, 39.948),
    "Se": ("Selenium", 34, 78.971),
    "Br": ("Bromine", 35, 79.904),
    "Kr": ("Krypton", 36, 83.798),
    "I": ("Iodine", 53, 126.904),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, 222),
    "Ts": ("Tennessine", 117, 294),
    "Og": ("Oganesson", 118, 294)
}


# Function to search for an element
def check_element(event):

    # Get the symbol entered by the user
    Element1 = document.getElementById("Element1").value
    Element1 = Element1.strip().capitalize()

    # Retrieve element information from the dictionary
    result = non_metals.get(
        Element1, ("Element not found", "-", "-")
    )

    # Display the result
    if result[0] == "Element not found":
        document.getElementById("result").innerHTML = (
            "Element not found in the non-metals list."
        )

    else:
        document.getElementById("result").innerHTML = (
            f"<strong>Symbol:</strong> {Element1}<br>"
            f"<strong>Element:</strong> {result[0]}<br>"
            f"<strong>Atomic Number:</strong> {result[1]}<br>"
            f"<strong>Atomic Mass:</strong> {result[2]}"
        )
