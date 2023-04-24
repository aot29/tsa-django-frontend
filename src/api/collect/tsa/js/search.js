// these GET parameters are not really search parameters,
// so they are not shown as tags in the results page
var skipKeys = [
    'language', 'page', 'show', 'order_by', 'sort', 'results_per_page',
    'map_max', 'prev_of', 'next_of', 'edit_search', 'requested', 'show_not_downloadable'
]


/** Hook on form submit */
document.addEventListener("DOMContentLoaded", () => {
    $("#search_form").submit(function(event){

        // search description and/or notes
        description = $('#search-description').val()
        if ($('#description_checkbox').is(':checked')) {
          $('#search-description-hidden').val(description);
        } else {
          $('#search-description-hidden').val(null);
        }

        if ($('#notes_checkbox').is(':checked')) {
          $('#search-notes-hidden').val(description)
        } else {
          $('#search-notes-hidden').val(null);
        }

        // store requested fields in hidden input "requested"
        document.getElementById('requested').value = settings.get();

        // store show not downloadable in hidden input "show_not_downloadable"
        document.getElementById('show_not_downloadable').value = settings.get_show_not_downloadable();
    });
});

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
    // clear taxonomy tree
    initSpecies();
    // clear standard form fields
    document.getElementById("search_form").reset();
}

/* unique file id popup */
function openById() {
    var id = $('#search_uid').val();
    var href = `/search/showdetails.html?unique_identifier=${id}`;
    document.location.href = href;
};

/* open search in new tab */
var new_tab = false;
function toggleOpenTab() {
    new_tab = $('#new_tab').prop('checked');
    if (new_tab)
        $('#search_form').prop('target', '_blank');
    else
        $('#search_form').prop('target', '');
}

/* fill form fields when no results found */
document.addEventListener("DOMContentLoaded", () => {
    if ( $('#search_form') ) {
        has_search_params = false;
        var url = new URL(window.location);
        url.searchParams.forEach((value, key) => {
            // loop through GET parameters but skip some (like page number etc.)
            // skipKeys is defined in search.js
            if (value && !skipKeys.includes(key) ) {
                // there is a search form
                // and at least one search param has a value
                has_search_params = true;
                return false; // exit forEach
            }
        });
        // at least one search param was found, fill the form
        if (has_search_params) fill_search_form(url);
    }
});

/** When empty results detected, take the values
from the GET parameters and re-fill the search form fields. */
function fill_search_form(url) {
    // loop through GET params which have a value,

    url.searchParams.forEach((value, key) => {
        if ( value && check_param(key, value) ) {
            // get corresponding search form input and set its value

            // handle species DE / EN
            if (key == 'Deutscher_Name' || key == 'English_Name') {
                $('#selectedField').val('common_name');
                $('#buttonSpecies').text(translations[locale][key]);
                $(`[name='species']`).attr('name', key);
                el = $(`[name='${key}']`);

            // handle browse by systematics
            } else if (key == 'taxon') {
                showTree();
                taxon_url = new URL(localStorage.getItem('taxon_query'));
                level_idx = 0;
                taxon_name = taxon_url.searchParams.get('class')
                $.ajax(
                    taxon_url.href, { 'success': drawTree}
                );

            // handle all other form fields
            } else {
                var el = $(`[name='${key}']`);
            }

            if (el) {
                fill_form_field(el, value);

                // get the enclosing collapsible row of this form input
                var collapsible = get_collapsible(el);
                if (collapsible) {
                    // un-collapse this part of the form
                    collapsible.attr('class', 'show');
                }
            }
        }
        // handle special case
        fill_description(key, value);
    });
}

function check_param(key, value) {
    return !skipKeys.includes(key) // skip params that are not form fields
           && !(key == 'from_year' && value == '1900') // dates are not defaults
           && !(key == 'to_year' && value == new Date().getFullYear());
}

/** Fill-in the value from the corresponding GET parameter */
function fill_form_field(el, value) {
    if (el && el.length > 0 && el.get(0).nodeName == 'INPUT') {

        var el_type = el.get(0).type

        // special treatment for date slider
        if (el.get(0).name == 'from_year') {
            document.getElementById('fromSlider').value = value
        }
        if (el.get(0).name == 'to_year') {
            document.getElementById('toSlider').value = value
        }

        // text, hidden, etc. inputs
        if ( el_type == 'search' || el_type == 'text' || el_type == 'hidden' || el_type == 'number')
            el.val(value);
        // checkboxes
        else if ( el_type == 'checkbox')
            for (var i = 0; i < el.length; i++ )
                if (el.get(i).value == value)
                    el.get(i).checked = true;
    }
}

/**
 description and notes are a special case,
 as the actual value is stored in a hidden field.
 the hidden field is handled by the main loop,
 but the text input field and checkboxes
 displayed to the user have to be filled too
*/
function fill_description(key, value) {
    if ( key == 'description' ) {
        $('#search-description').val(value);
        $('#description_checkbox').checked = true;
    } else if ( key == 'notes' ) {
        $('#search-description').val(value);
        $('#notes_checkbox').checked = true;
    }
}


/** get the collapsible "accordion" element wrapping this input element */
function get_collapsible(el, counter = 0) {
    counter++;
    if (el.attr('class') != 'collapse' && counter < 10) {
        el = get_collapsible(el.parent(), counter);
    }
    return el;
}

/* "Edit last search" button */

/** enable "edit last search" button */
document.addEventListener("DOMContentLoaded", () => {
    var url = get_search_url();
    var keys = Array.from( url.searchParams.keys() );
    if (keys.includes('edit_search')) return; // editing a search already

    var edit_el = document.getElementById('edit_last_search');
    if (edit_el) {
        var last_search_params = localStorage.getItem('last_search_params');
        if (last_search_params) {
            $('#edit_last_search').removeClass('disabled');
        }
    }
});

/** get the URL of the search coresponding to this page, which is different
depending on whether this page is a results list or a details view.
*/
function get_search_url() {
    var url = new URL(window.location);
    // are we on a details page and this page comes from a search?
    // as opposed to a details page coming from an external link.
    if  (url.href.includes('showdetails.html')
        && document.referrer && document.referrer.includes('search/query.html')
    )
        url = new URL(document.referrer);

    return url;
}

/** add edit_search=true GET parameter to search parameters, reload */
function edit_search() {
    var last_search_params = localStorage.getItem('last_search_params');
    document.location.href = `/search/query.html?${last_search_params}&edit_search=true`;
}

/** Delete last search from local storage, reload */
function new_search() {
    localStorage.removeItem('last_search_params');
    localStorage.removeItem('page_num');
    localStorage.removeItem('page_result_ids');
    localStorage.removeItem('total_pages');
    document.location.href = `/search/query.html?language=${readLocale()}`;
}
