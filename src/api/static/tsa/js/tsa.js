/** 
Set the text and value of the pulldown buttons 
to the chosen entry in the pulldown. 
*/
$(function(){
    $(".dropdown-menu a").click(function(){ 
        $(".btn:first-child").text($(this).text());
        $(".btn:first-child").val($(this).text());
    });
});

/** GUI elements localizations */
// Read locale from URL 
var url = new URL(window.location);
locale = url.searchParams.get('language');
if (!locale) locale = "deutsch";

const translations = {
    "english": {
        "search_scientific_name": "Species scientific name (Latin)",
        "search_common_name": "Species common name (English)",
        "search_description": "Description contains"
    },
    "deutsch": {
        "search_scientific_name": "Artname (Latein)",
        "search_common_name": "Deutscher Name",
        "search_description": "Beschreibung enthält"
    },
}

// Replace default texts with translated texts
document.addEventListener("DOMContentLoaded", () => {
  document
    // Find all elements that have the key attribute
    .querySelectorAll("[data-i18n-key]")
    .forEach(translateElement);
});
function translateElement(element) {
  const key = element.getAttribute("data-i18n-key");
  const translation = translations[locale][key];
  element.innerText = translation;
}

// Language switcher buttons
function setLanguage(lang) {
    var url = new URL(window.location);
    url.searchParams.set('language', lang);
    window.location.href = url.href;
}

/** Autocomplete */
document.addEventListener("DOMContentLoaded", () => {
    $('#selectedField').val('species')
    setAutocomplete();
});

function setAutocomplete(autocomplete) {
    $('#search-main').autoComplete({
        resolver: 'custom',
        events: {
            search: function (qry, callback) {
                $.ajax(
                    '/search/autocomplete.json',
                    {data:{'q': qry, 'field': $('#selectedField').val()}}
                ).done(function (res) {
    				callback(res)
    			});
            }
        }
    });
}

