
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

/* ORDER results table*/
document.addEventListener("DOMContentLoaded", () => {
    if ( $('#results_table')) {
        var url = new URL(window.location);

        // get the 'order' param
        var order = url.searchParams.get('order_by');
        if (!order)
            order = 'species';
            
        // get the 'sort' param
        var sort = url.searchParams.get('sort');
        if (!sort)
            sort = 'asc';
               
        // add links to header, but only to those with class 'sortable'
        $('#results_table th.sortable').each(
            function(i) {
                // get the order out of the th id,
                // e.g. get the 'species' out of id="th_species"
                var th_order = $('#results_table th')[i].id.split('th_', 2)[1]

                // make a new url with the order param corresponding to the header
                var url = new URL(window.location);
                url.searchParams.set('order_by', th_order);

                // if the table is already ordered by this th, 
                // inverse the sorting, else sort is 'asc' by default
                var th_sort = 'asc';
                if (th_order == order) {
                    if (sort == 'asc') th_sort='desc';
                }
                url.searchParams.set('sort', th_sort);

                // add link to th
                var inner = $('#results_table th')[i].innerHTML;
                inner = `<a href="${url.href}">${inner}</a>`;
                $('#results_table th')[i].innerHTML = inner;
        });

        // add an arrow to the header
        var arrow_fas = 'fa-long-arrow-up'; // fontawesome class
        if (sort == 'desc')
            arrow_fas = 'fa-long-arrow-down';
        var arrow = `<i class="fa ${arrow_fas}" aria-hidden="true"></i>`;
        $(`#th_${order}`).html($(`#th_${order}`).html() + '&nbsp;' + arrow);
    }
});

/* Download formats */
function downloadCSV() {
    var url = new URL(window.location);
    url.pathname = "/search/query.csv";
    document.location.href = url.href;
}
function downloadJSON() {
    var url = new URL(window.location);
    url.pathname = "/search/query.json";
    // open json in new window, as browser will try to display it
    window.open(url.href, "_blank");
}
function downloadKML() {
    var url = new URL(window.location);
    url.pathname = "/search/geo.kml";
    document.location.href = url.href;
}
function downloadGeoJSON() {
    var url = new URL(window.location);
    url.pathname = "/search/geo.json";
    // open json in new window, as browser will try to display it
    window.open(url.href, "_blank");
}
/* TABS (Table, Map)*/
document.addEventListener("DOMContentLoaded", () => {
    if ($('#mapLink')) {
        var url = new URL(window.location);
        url.pathname = "/search/map.html";
        $('#mapLink').attr('href', url)
    }
    
    if ($('#tableLink')) {
        var url = new URL(window.location);
        url.pathname = "/search/query.html";
        $('#tableLink').attr('href', url)
    }
});

/* unique file id popup */
function openById() {
    var id = $('#search_uid').val();
    var href = `/search/showdetails.html?unique_identifier=${id}`;
    document.location.href = href;
};

/* search result tags */
document.addEventListener("DOMContentLoaded", () => {
    // these parameters are not useful search result tags
    var skipKeys = [
        'language', 'page', 'show', 'order_by', 'sort',
    ]

    if ($('#tags')) {
        var tagsHTML = '';
        var url = new URL(window.location);
        url.searchParams.forEach((value, key) => {
            if (value && !skipKeys.includes(key) ) {
                tagLabel = document.createElement('span');
                var attName = key;
                var attVal = value;

                // skip year tags when the default values are shown, e.g. from year: 1900 
                if (key == 'from_year' && value == '1900') return;
                if (key == 'to_year' && value == new Date().getFullYear()) return;

                // taxon tag are in the form level_taxon, e.g. class_Aves, split these
                if (key == 'taxon') {
                    attName = value.split('_')[0];
                    attVal = value.split('_')[1];
                }


                // translate tags
                tagLabel.setAttribute('i18n-key', attName);
                translateElement(tagLabel);
                                
                // handle tag for map search
                if (key == "map_sw_lat") {
                    // draw tag as button. Click on it to remove search parameter
                    tagsHTML += `
                        <button type="button" class="btn btn-outline-secondary btn-sm tag"
                         onClick="removeMapTags();">
                            ${tagLabel.innerHTML} <i class="fas fa-times"></i>
                        </button>
                    `;
                                        
                } else if (["map_sw_lon", "map_ne_lat", "map_ne_lon"].includes(key)) {
                    return;

                } else {
                    // draw tag as button. Click on it to remove search parameter
                    tagsHTML += `
                        <button type="button" class="btn btn-outline-secondary btn-sm tag"
                         onClick="removeTag('${key}');">
                            ${tagLabel.innerHTML}: ${attVal} <i class="fas fa-times"></i>
                        </button>
                    `;
                }
            }
        })
        $('#tags').html(tagsHTML)
    }
});

function removeTag(key) {
    var tagLink = new URL(window.location);
    tagLink.searchParams.set(key, '');
    location.href = tagLink;
}

function removeMapTags() {
    var tagLink = new URL(window.location);
    tagLink.searchParams.set("map_sw_lat", '');
    tagLink.searchParams.set("map_sw_lon", '');
    tagLink.searchParams.set("map_ne_lat", '');
    tagLink.searchParams.set("map_ne_lon", '');
    location.href = tagLink;
}

/* open search in new tab */
var new_tab = false;
function toggleOpenTab() {
    new_tab = $('#new_tab').prop('checked');
    if (new_tab)
        $('#search_form').prop('target', '_blank');
    else 
        $('#search_form').prop('target', '');
}