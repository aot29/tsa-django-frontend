
/** GUI elements localizations */
locale = readLocale();

// Read locale from URL 
function readLocale() {
    var url = new URL(window.location);
    var locale = url.searchParams.get('language');
    if (!locale) locale = "deutsch";
    return locale;
}

// mark language button active
// "deutsch" is default, so only change for "english"
document.addEventListener("DOMContentLoaded", () => {
    if (locale == "english") {
        $('#language_english').toggleClass('active');
        $('#language_deutsch').toggleClass('active');
    }
});


// Handle language switcher buttons
function setLanguage(lang) {
    var url = new URL(window.location);
    url.searchParams.set('language', lang);
    window.location.href = url.href;
}

// Replace default texts with translated texts
// texts are loaded from i18n.json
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


/** 
Set the text and value of the "species" menu button 
to the chosen entry in the pulldown (e.g. "Artname(Latein)"). 
*/
$(function(){
    $(".dropdown-menu a").click(function(){ 
        $("#buttonSpecies:first-child").text($(this).text());
        $("#buttonSpecies:first-child").val($(this).text());
    });
});

