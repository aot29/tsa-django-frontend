// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    // SPECIES
    // set value of selected field from pulldown (e.g. "species nale (latin)")
    $('#selectedField').val('species')
    // set autocomplete callback
    setAutocompleteSpecies();

    // LOCATION
    setAutocomplete('#search_country', '/search/countries.json');
    setAutocomplete('#search_state', '/search/states.json');
    setAutocomplete('#search_area', '/search/areas.json');
    setAutocomplete('#search_scene', '/search/scenes.json');
    setAutocomplete('#search_locality', '/search/localities.json');

    // OBSERVATION
    setAutocomplete('#search_habitat', '/search/habitats.json');
    setAutocomplete('#search_sound_type', '/search/sound_types.json');

    // RECORDING
    setAutocomplete('#search_recordist', '/search/recordist.json');
    setAutocomplete('#search_equipment', '/search/equipment.json');
    setAutocomplete('#search_collection', '/search/collection.json');
    setAutocomplete('#search_uid', '/search/uid.json');
});

/**
Handle autocomplete (general function, special functions see below).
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

/** autocomplete species input */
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
