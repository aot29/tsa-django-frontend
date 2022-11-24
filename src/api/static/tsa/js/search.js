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

/** get the 'order_by' GET param from the page URL */
function getOrderParam() {
    var url = new URL(window.location);
    var order = url.searchParams.get('order_by');
    if (!order)
        order = 'species';
    return order;
}

/** get the 'sort' GET param from the page URL  */
function getSortParam() {
    var url = new URL(window.location);
    var sort = url.searchParams.get('sort');
    if (!sort)
        sort = 'asc';
    return sort;
}

document.addEventListener("DOMContentLoaded", () => {
    if ( $('#results_table')) {
        var url = new URL(window.location);

        // get the 'order' param
        var order = getOrderParam();
            
        // get the 'sort' param
        var sort = getSortParam();
               
        // add links to header, but only to those with class 'sortable'
        $('#results_table th.sortable').each(
            function(i) {
                // get the order value out of the th element id,
                // e.g. get the 'species' out of id="th_species"
                var th_order = $('#results_table th')[i].id.split('th_', 2)[1]

                // add link to th
                var inner = $('#results_table th')[i].innerHTML;
                inner = `<span onClick="orderBy(event, '${th_order}')">${inner}<span>`;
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

/**
Dealing with ordering and sorting of the result table.
The table can be sorted by multiple columns (pressing CTRL-key) 
*/
function OrderObj() {
    /** Initialize with defaults */
    this.order = [{
        'order': 'species',
        'sort': 'asc'
    }],

    /** Parse oder and sorting from GET params of current page URL*/
    this.parseFromParam = function() {
        var url = new URL(window.location);
        var order = url.searchParams.get('order_by').split('|');
        if (!order)
            order = ['species'];
        var sort = url.searchParams.get('sort').split('|');
        if (!sort)
            sort = ['asc'];
        if (order.length != sort.length) throw new Error('Could not parse URL');

        this.order = [];
        for ( var i = 0; i < order.length; i++ ) {
            this.order.push({
                'order': order,
                'sort': sort
            });
        }
    },

    /** 
    Sets the order and sort values to a single value.
    */
    this.setOrder = function(order, sort='asc') {
        this.order = [{
            'order': order,
            'sort': sort
        }];   
    },

    /**
    Adds an order. 
    */
    this.addOrder = function(order, sort) {
        var found = false;
        // If the order already active, overwrite its 'sort' value
        for ( var i = 0; i < len(this.order); i++ ) {
            if (this.order[i].order == order ) {
                this.order[i].sort = sort;
                found = true;
                break;
            }
        }
        // the order not active, append it
        if (!found) {
            this.order.push({
                'order': order,
                'sort': sort
            });
        }
    },

    /** Checks whether the requested "new_order" 
    is already in the order array. */    
    this.contains = function(new_order) {
        for ( var i = 0; i < this.order.length; i++ )
            if (this.order[i].order == new_order) 
                return true;
        return false;
    },
    
    /** Reverse the sorting order */
    this.reverseSort = function(new_order) {
        for ( var i = 0; i < this.order.length; i++ ) {
            if (this.order[i].order == new_order) {
                if (this.order[i].sort == 'asc') this.order[i].sort = 'desc';
                else this.order[i].sort = 'asc';
            }    
        }
    },
    
    /** Returns the current page URL with GET parameters 
    for order_by and sort set to this objects values. 
    When multiple orders and sorts are present, values are separated by '|'
    */
    this.toUrl = function() {
        var url = new URL(window.location);
        var orders = [];
        var sorts = [];
        for ( var i = 0; i < this.order.length; i++ ) {
            orders.push( this.order[i].order );
            sorts.push( this.order[i].sort );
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

    // clicked on a new column
    } else if (event.ctrlKey) {
        orderObj.addOrder(th_order, 'asc');
        
    // clicked on a new column, while holding CTRL-Key
    } else {
        orderObj.setOrder(th_order, 'asc');
    }
    
    window.location = orderObj.toUrl();
}


function orderBy_ALT(event, th_order) {

    // get the 'order_by' GET param from the page URL
    var old_order = getOrderParam();
    var sort = getSortParam();

    // if order_by URL param is empty, set it to the selected table header
    if (!old_order) new_order = th_order

    // if param is not empty, and ctrl key was NOT pressed, replace the order
    else if (!event.ctrlKey)
        new_order = th_order;

    // ctrl was pressed, append the clicked table header, separated by '|'    
    else {
        var orders = order.split('|');
        if (!orders.includes(th_order))
            orders.append(th_order);
        new_order = orders.join('|'); 
    }
    
    var url = new URL(window.location);
    url.searchParams.set('order_by', new_order);

    // if the table is already ordered by the th that triggered the event, 
    // inverse the sorting, else sort is 'asc' by default
    var th_sort = 'asc';
    if (th_order == old_order) {
        if (sort == 'asc') th_sort='desc';
    }
    url.searchParams.set('sort', th_sort);
    window.location=url
}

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