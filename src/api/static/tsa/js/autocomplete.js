/***************************
 SPECIES 
 ***************************/

// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    $('#selectedField').val('species')
    setAutocompleteSpecies();
});

// autocomplete species input
function setAutocompleteSpecies(autocomplete) {
    $('#search-main').autoComplete({
        resolver: 'custom',
        events: {
            search: function (qry, callback) {
                $.ajax(
                    '/search/species.json',
                    {
                        data:{
                            'q': qry, /* the query string */
                            'field': $('#selectedField').val(), /* latin or common name */
                            'language': readLocale() /* The langauge selected */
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
 LOCATION
 ***************************/
// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    setAutocomplete('#search_country', '/search/countries.json');
    setAutocomplete('#search_state', '/search/states.json');
    setAutocomplete('#search_area', '/search/areas.json');
    setAutocomplete('#search_locality', '/search/localities.json');
});

/**
Handle autocomplete.
inputId: DOM Id of the input element tp autocomplete (e.g. '#search_country')
apiUrl: URL (relative) of the backend API that returns a JSON list of values (e.g. '/search/countries.json')
*/
function setAutocomplete(inputId, apiUrl) {
    $(inputId).autoComplete({
        resolver: 'custom',
        events: {
            search: function (qry, callback) {
                $.ajax(
                    apiUrl,
                    {
                        data:{
                            'q': qry, /* the query string */
                            'language': readLocale() /* the language selected on the page */
                        }
                    }
                ).done(function (res) {
    				callback(res)
    			});
            }
        }
    });
}
