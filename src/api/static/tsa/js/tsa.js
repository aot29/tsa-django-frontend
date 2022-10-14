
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

/** 
Set the text and value of the "species" menu button 
to the chosen entry in the pulldown (e.g. "Artname(Latein)"). 
*/
$(function(){
    $(".dropdown-menu a").click(function(){ 
        $(".btn:first-child").text($(this).text());
        $(".btn:first-child").val($(this).text());
    });
});

/** Autocomplete */

// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    $('#selectedField').val('species')
    setAutocomplete();
});

// set autocomplete on menu change
function setAutocomplete(autocomplete) {
    $('#search-main').autoComplete({
        resolver: 'custom',
        events: {
            search: function (qry, callback) {
                $.ajax(
                    '/search/autocomplete.json',
                    {
                        data:{
                            'q': qry, /* the query string */
                            'field': $('#selectedField').val(), 
                            'language': readLocale()
                        }
                    }
                ).done(function (res) {
    				callback(res)
    			});
            }
        }
    });
}

