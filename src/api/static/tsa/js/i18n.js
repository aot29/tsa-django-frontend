const translations = {
    "english": {
        "search_scientific_name": "Species scientific name (Latin)",
        "search_common_name": "Species common name (English)",
        "search_description": "Description contains",
        "search_species_name": "Search by species name",
        "search_location": "Location",
        "search_country": "Country"
    },
    "deutsch": {
        "search_scientific_name": "Artname (Latein)",
        "search_common_name": "Deutscher Name",
        "search_description": "Beschreibung enthält",
        "search_species_name": "Suche nach Artennamen",
        "search_location": "Standort",
        "search_country": "Land"
    },
}

// Replace default texts with translated texts
document.addEventListener("DOMContentLoaded", () => {
  document
    // Find all elements that have the key attribute
    .querySelectorAll("[data-i18n-key]")
    .forEach(translateElement);
});
// Translate each GUI element 
// (e.g. "Artname (Latein)" -> "Species scientific name (Latin)")
function translateElement(element) {
  const key = element.getAttribute("data-i18n-key");
  const translation = translations[locale][key];
  element.innerText = translation;
}
