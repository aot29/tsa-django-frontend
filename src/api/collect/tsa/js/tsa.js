/** GUI elements localizations */
locale = readLocale();

// Read locale from URL
function readLocale() {
    var url = new URL(window.location);
    var locale = url.searchParams.get('language');
    if (!locale) {
        if (url.hostname.includes('animalsoundarchive.org'))
            locale = 'english';
        else
            locale = "deutsch";
    }
    return locale;
}

// mark language button active
// "deutsch" is default, so onload
// only change for "english" in GET param language
document.addEventListener("DOMContentLoaded", () => {
    if (locale == "english") {
        $('#language_english').toggleClass('active');
        $('#language_deutsch').toggleClass('active');
        // set the language hidden field
        $('#language').val(locale)
    }
});

// Handle language switcher buttons
function setLanguage(lang) {
    var url = new URL(window.location);
    url.searchParams.set('language', lang);
    window.location.href = url.href;
}

function translate_all() {
  document
    // Find all elements that have the key attribute
    .querySelectorAll("[i18n-key]")
    .forEach(translateElement);
}

// Replace default texts with translated texts
// texts are loaded from i18n.json
document.addEventListener("DOMContentLoaded", () => {
    translate_all();
});
// Translate each GUI element
// (e.g. "Artname (Latein)" -> "Species scientific name (Latin)")
function translateElement(element) {
    try {
        const key = element.getAttribute("i18n-key");
        const translation = translations[locale][key];
        if (typeof translation == 'undefined') throw(`No translation found for locale "${locale}" and key "${key}".`);
        element.innerText = translation;
    } catch(err) {
        console.log(err);
    }
}
