/***************************
 Autocomplete SPECIES input 
 ***************************/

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

/***************************
 Load list of COUNTRIES 
 ***************************/
// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    setAutocompleteCountries();
});

// set autocomplete on menu change
function setAutocompleteCountries(autocomplete) {
    $('#search-countries').autoComplete({
        resolver: 'custom',
        events: {
            search: function (qry, callback) {
                $.ajax(
                    '/search/countries.json',
                    {
                        data:{
                            'q': qry, /* the query string */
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
