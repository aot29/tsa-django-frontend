// set autocomplete on load
document.addEventListener("DOMContentLoaded", () => {
    // SPECIES
    // set value of selected field from pulldown (e.g. "species name (latin)")
    // $('#selectedField').val('species')
    // set autocomplete callback
    setAutocompleteSpecies();

    // LOCATION
    setAutocomplete('#search_country', '/autocomplete/countries.json');
    setAutocomplete('#search_state', '/autocomplete/states.json');
    setAutocomplete('#search_area', '/autocomplete/areas.json');
    setAutocomplete('#search_scene', '/autocomplete/scenes.json');
    setAutocomplete('#search_locality', '/autocomplete/localities.json');

    // OBSERVATION
    setAutocomplete('#search_habitat', '/autocomplete/habitats.json');
    setAutocomplete('#search_sound_type', '/autocomplete/sound_types.json');

    // RECORDING
    setAutocomplete('#search_recordist', '/autocomplete/recordist.json');
    setAutocomplete('#search_equipment', '/autocomplete/equipment.json');
    setAutocomplete('#search_collection', '/autocomplete/collection.json');
    setAutocomplete('#search_tape', '/autocomplete/tapes.json');
    setAutocomplete('#search_uid', '/autocomplete/uid.json');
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
                    '/autocomplete/species.json',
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
