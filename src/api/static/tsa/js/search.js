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
    document.getElementById("search_form").reset();
}

/** PAGER
 Set pager buttons */
document.addEventListener("DOMContentLoaded", () => {

    /* next/last/previous/first page buttons */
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
    
    /* results per page */
    var url = new URL(window.location);
    var results_per_page = url.searchParams.get('results_per_page');
    if (!results_per_page || results_per_page=='') results_per_page = 10;
    $('#results_per_page').val(results_per_page);
    
});

/** change number of results per page */
function repage(el) {
    var url = new URL(window.location);
    url.searchParams.set('results_per_page', el.value);
    window.location.href = url.href;
}

/* TABLE SORT BY COLUMN
*/

/** get the 'order_by' GET param from the page URL */
function getOrderParam() {
    var url = new URL(window.location);
    var orders = url.searchParams.get('order_by');
    if (!orders)
        order = ['species'];
    else
        order = orders.split('|');
    return order;
}

/** get the 'sort' GET param from the page URL  */
function getSortParam() {
    var url = new URL(window.location);
    var sorts = url.searchParams.get('sort');
    if (!sorts)
        sort = ['asc'];
    else
        sort = sorts.split('|');
    return sort;
}

/** add onclick events and arrows to the results table */
document.addEventListener("DOMContentLoaded", () => {
    if ( $('#results_table')) {
        var url = new URL(window.location);

        // get the 'order' param
        var orders = getOrderParam();
            
        // get the 'sort' param
        var sorts = getSortParam();
               
        // add onclick to column header, but only to those with class 'sortable'
        $('#results_table th.sortable').each(
            function(i) {
                var th_el = $('#results_table th.sortable')[i];
                // get the order value out of the th element id,
                // e.g. get the 'species' out of id="th_species"
                var th_order = th_el.id.split('th_', 2)[1]
                // add link to th
                var inner = th_el.innerHTML;
                inner = `<span onClick="orderBy(event, '${th_order}')">${inner}<span>`;
                th_el.innerHTML = inner;
        });

        // add an arrow to the selected column headers
        for ( var i = 0; i < orders.length; i++ ) {
            var order = orders[i];
            var sort = sorts[i];            
            if (sort == 'desc')
                arrow_fas = 'fa-long-arrow-down';
            else
                arrow_fas = 'fa-long-arrow-up';
            var arrow = `<i class="fa ${arrow_fas}" aria-hidden="true"></i>`;
            $(`#th_${order}`).html($(`#th_${order}`).html() + '&nbsp;' + arrow);
        }
    }
});

/**
Dealing with ordering and sorting of the result table.
The table can be sorted by multiple columns (pressing CTRL-key) 
*/
function OrderObj() {
    /** Initialize with defaults */
    this.value = [{
        'order': 'species',
        'sort': 'asc'
    }],

    /** Parse oder and sorting from GET params of current page URL*/
    this.parseFromParam = function() {
        var url = new URL(window.location);
        // parse "order_by" param
        var order = url.searchParams.get('order_by');
        if (!order)
            order = ['species'];
        else
            order = order.split('|');
        // parse "sort" param
        var sort = url.searchParams.get('sort');
        if (!sort)
            sort = ['asc'];
        else
            sort = sort.split('|');
        if (order.length != sort.length) throw new Error('Could not parse URL');

        this.value = [];
        for ( var i = 0; i < order.length; i++ ) {
            this.value.push({
                'order': order[i],
                'sort': sort[i]
            });
        }
    },

    /** 
    Sets the order and sort values to a single value.
    */
    this.setValue = function(order, sort='asc') {
        this.value = [{
            'order': order,
            'sort': sort
        }];   
    },

    /**
    Adds an order. 
    */
    this.addValue = function(order, sort) {
        var found = false;
        // If the order already active, overwrite its 'sort' value
        for ( var i = 0; i < this.value.length; i++ ) {
            if (this.value[i].order == order ) {
                this.value[i].sort = sort;
                found = true;
                break;
            }
        }
        // the order not active, append it
        if (!found) {
            this.value.push({
                'order': order,
                'sort': sort
            });
        }
    },

    /** Checks whether the requested "new_order" 
    is already in the order array. */    
    this.contains = function(new_order) {
        for ( var i = 0; i < this.value.length; i++ )
            if (this.value[i].order == new_order) 
                return true;
        return false;
    },
    
    /** Reverse the sorting order */
    this.reverseSort = function(new_order) {
        for ( var i = 0; i < this.value.length; i++ ) {
            if (this.value[i].order == new_order) {
                if (this.value[i].sort == 'asc') this.value[i].sort = 'desc';
                else this.value[i].sort = 'asc';
            }    
        }
    },
    
    /** Remove all other orders but this one */
    this.clearAllButThis = function(new_order) {
        new_value = [];
        for ( var i = 0; i < this.value.length; i++ ) {
            if (this.value[i].order == new_order) {
                new_value.push(this.value[i]);
                break; 
            }    
        }
        this.value = new_value;
    },

    /** Returns the current page URL with GET parameters 
    for order_by and sort set to this objects values. 
    When multiple orders and sorts are present, values are separated by '|'
    */
    this.toUrl = function() {
        var url = new URL(window.location);
        var orders = [];
        var sorts = [];
        for ( var i = 0; i < this.value.length; i++ ) {
            orders.push( this.value[i].order );
            sorts.push( this.value[i].sort );
        }
        url.searchParams.set('order_by', orders.join('|') );
        url.searchParams.set('sort', sorts.join('|') );
        return url;
    }
}

/**
Handle click on table header for ordering results

event: the mouse event that triggered this
th_order: table header clicked now
*/
function orderBy(event, th_order) {
    var orderObj = new OrderObj();
    orderObj.parseFromParam();

    // if the table is already ordered by the th that triggered the event, 
    // inverse the sorting
    if (orderObj.contains(th_order)) {
        orderObj.reverseSort(th_order);
        if (!event.ctrlKey)
            orderObj.clearAllButThis(th_order);

    // clicked on a new column, while holding CTRL-Key
    } else if (event.ctrlKey) {
        orderObj.addValue(th_order, 'asc');
        
    // clicked on a new column
    } else {
        orderObj.setValue(th_order, 'asc');
    }
    
    window.location = orderObj.toUrl();
}



/* DOWNLOADS
Download formats */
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

/* TAGS
search result tags */
document.addEventListener("DOMContentLoaded", () => {
    // these parameters are not useful search result tags
    var skipKeys = [
        'language', 'page', 'show', 'order_by', 'sort', 'results_per_page', 
        'map_max', 'prev_of', 'next_of'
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

                // handle tags for recording types
                if (key == 'recording_type') {
                    attVal = `${translations[locale]['search_recording_type_' + attVal]} (${attVal})`;
                }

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