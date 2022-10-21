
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
// "deutsch" is default, so onload 
// only change for "english" in GET param language
document.addEventListener("DOMContentLoaded", () => {
    if (locale == "english") {
        $('#language_english').toggleClass('active');
        $('#language_deutsch').toggleClass('active');
        // set the language hidden field
        $('#language').val('value', locale)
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
    .querySelectorAll("[i18n-key]")
    .forEach(translateElement);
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


/** 
Set the text of the "species" menu button 
and the name of the species input 
to the chosen entry in the pulldown (e.g. "Artname(Latein)"). 
*/
$(function(){
    $(".dropdown-menu a").click(function(){ 
        $("#buttonSpecies:first-child").text($(this).text());
        $("#buttonSpecies:first-child").val($(this).text());
        
        // selectedField is the hidden field 
        // that stores the value selected in the pulldown
        var selected = $('#selectedField').val()
        if (selected == 'common_name') {
            if (locale == 'deutsch') {
                $('#search-main').attr('name', 'Deutscher_Name')
            } else {
                $('#search-main').attr('name', 'English_Name')
            }
        } else {
            $('#search-main').attr('name', 'species')
        }
    });
});

/** Clear all fields in search form */
function clearForm() {
    document.getElementById("search_form").reset();
}

// Set pager links
document.addEventListener("DOMContentLoaded", () => {
    var first_url = new URL(window.location);
    first_url.searchParams.set('page', 1);
    $('#first_page_link').attr('href', first_url)

    if ($('#previous_page_number')) {
        var prev_url = new URL(window.location);
        prev_url.searchParams.set('page', $('#previous_page_number').val());
        $('#previous_page_link').attr('href', prev_url)
    }

    if ($('#next_page_number')) {
        var next_url = new URL(window.location);
        next_url.searchParams.set('page', $('#next_page_number').val());
        $('#next_page_link').attr('href', next_url)
    }

    var last_url = new URL(window.location);
    last_url.searchParams.set('page', $('#num_pages').val());
    $('#last_page_link').attr('href', last_url)
});
