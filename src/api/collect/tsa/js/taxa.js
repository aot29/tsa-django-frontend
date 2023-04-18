/**
Functions for the taxonomic tree under
"Broswe by systematics" button
**/

document.addEventListener("DOMContentLoaded", () => {
    //initSpecies();
});

function initSpecies() {
    uncheck_all_taxa();
    $('#search_species').show();
    $('#browse_taxa').hide();
}

function uncheck_all_taxa() {
    var all_checkboxes = $('input[name=taxon]');
    for (var i = 0; i < all_checkboxes.length; i++) {
        all_checkboxes[i].checked = false;
    }
}

/*
Called when the tree is initialized.
Calling taxon.json without any parameters returms a list of taxon classes
*/

function showTree() {
    $('#search_species').hide();
    $('#search_species_name_button').hide();
    $('#browse_taxa').css({'display': 'flex'});
    $('#search_species_name_button').show();
    // clear species search
    $('#search-main').val('')
    $('#search_background').prop('checked', false)
}

var show_all = false; // whether to show all or only species with recordings
function initTaxa(show_all=false) {
    showTree();
    // draw tree
    show_all = show_all;
    $.ajax(`/search/taxon.json?show_all=${show_all}`, {success: drawTree});
}

/*
Called when click on '+' in tree
level is one of class, ordo, familia, genus
taxon is the name of the taxon as in the systems table in the database
*/
taxon_url = new URL(window.location);
taxon_url.pathname = '/search/taxon.json';
level = ['class', 'ordo', 'familia', 'genus', 'species'];
function openTaxon(taxon_level, taxon) {
    var level_name = level[taxon_level];
    // clear lower taxa than selected
    for (var i=taxon_level; i<level.length; i++) {
        taxon_url.searchParams.delete(level[i]);
    }
    // set requested taxon
    taxon_url.searchParams.set(level_name, taxon);

    // store taxon query in local storage
    localStorage.setItem("taxon_query", taxon_url.href);

    $.ajax(
        taxon_url.href, { 'success': drawTree}
    );
}

/*
Called when click on '-' in tree
*/
function closeTaxon(taxon_level, taxon) {
    var level_name = level[taxon_level-1];
    // clear lower taxa than selected
    for (var i=taxon_level; i<level.length; i++) {
        taxon_url.searchParams.delete(level[i]);
    }
    $.ajax(
        taxon_url.href, { 'success': drawTree}
    );
}

/* Draw the taxonomical tree */
function drawTree(data) {
    var html = '';
    html += drawTaxon(data, 0);

    // draw the tree on the page
    $('#tree').html(html);

    // mark selected entry
    taxon = new URL(window.location).searchParams.get('taxon');
    if (taxon) {
        $(`input[value='${taxon}']`).attr('checked', true)
    }
}

/*
Draw a node for any taxa (except for species, which is a leaf)

data is JSON, as in http://localhost:8000/search/taxon.json?class=Aves
taxon_level is an index for the global 'level' array
*/
function drawTaxon(data, taxon_level) {
    var html = '';
    Object.keys(data).forEach(
        function(taxon, i) {
            // node has additional attributes
            var taxon_de = data[taxon]['de'];
            var taxon_en = data[taxon]['en'];
            var count = data[taxon]['count'];

            if (!data[taxon]['children']) {
                // node is closed
                if (show_all || count > 0)
                    html += makeTaxonEl(taxon, taxon_de, taxon_en, taxon_level, count, false);

            } else {
                // node is opened
                if (show_all || count > 0) {
                    html += makeTaxonEl(taxon, taxon_de, taxon_en, taxon_level, count, true);
                    children_data = data[taxon]['children'];

                    if (level[taxon_level+1] == 'species')
                        // node represents a species, stop recursion
                        html += drawSpecies(children_data);
                    else
                        // recurse to children nodes
                        html += drawTaxon(children_data, taxon_level+1);
                }
            }
        }
    )
    return html;
}

/* Draw tree leaves for species in a genus

data is JSON containing all species in a genus, as in
   http://localhost:8000/search/taxon.json?class=Aves&ordo=Accipitriformes&familia=Accipitridae&genus=Accipiter
*/
function drawSpecies(data) {
    var html = '';
    Object.keys(data).forEach(
        function(taxon, i) {
            var taxon_de = data[taxon]['de'];
            var taxon_en = data[taxon]['en'];
            var count = data[taxon]['count'];
            if (show_all || count > 0)
                html += makeLeafEl(taxon, taxon_de, taxon_en, count);
        }
    )
    return html;
}

/*
Draws a HTML element for a single taxon.

taxon_name: string name of a taxon, e.g. 'Aves'
taxon_level: int index for the level array
opened: bool is the tree element opened ('+') or closed ('-')
*/
function makeTaxonEl(taxon, taxon_de, taxon_en, taxon_level, count, opened) {
    // localize taxon name, 'locale' is determined in tsa.js, print count
    if (locale == 'deutsch') {
        var taxon_name = (taxon_de)? `${taxon} (${taxon_de}, ${count})`: `${taxon} (${count})`;
    } else {
        var taxon_name = (taxon_en)? `${taxon} (${taxon_en}, ${count})`: `${taxon} (${count})`;
    }

    // taxon checkbox
    if (count > 0) {
        checkbox = `<input type="checkbox" name="taxon" value="${level[taxon_level]}_${taxon}"/>`;
        var taxon_name = `${taxon_name} ${checkbox}`;
    }

    if (!opened) {
        // taxon is 'closed', i.e. has no children in the JSON returned from the server
        response = `<div class="taxon taxon_level_${taxon_level}">
            <i class="fa fa-plus-square-o" onClick="openTaxon('${taxon_level}', '${taxon}')"></i>
            ${taxon_name}
        </div>`;
    } else {
        // taxon is 'opened'
        response = `<div class="taxon taxon_level_${taxon_level}">
            <i class="fa fa-minus-square-o" onClick="closeTaxon('${taxon_level}', '${taxon}')"></i>
            ${taxon_name}
        </div>`;
    }
    return response;
}
/*
Draws a HTML element for a single species.
taxon: string name of a taxon, e.g. 'Aves'
*/
function makeLeafEl(taxon, taxon_de, taxon_en, count) {
    // species are the last entry in global 'level' array defined above
    var taxon_level = 4;
    // localize taxon name, 'locale' is determined in tsa.js
    if (locale == 'deutsch') {
        var taxon_name = (taxon_de)? `<span class="species">${taxon}</span> (${taxon_de}, ${count})`: `<span class="species">${taxon} (${count})</span>`;
    } else {
        var taxon_name = (taxon_en)? `<span class="species">${taxon}</span> (${taxon_en}, ${count})`: `<span class="species">${taxon} (${count})</span>`;
    }
    // taxon checkbox
    if (count > 0) {
        checkbox = `<input type="checkbox" name="taxon" value="${level[taxon_level]}_${taxon}"/>`;
        var taxon_name = `${taxon_name} ${checkbox}`;
    }
    response = `<div class="taxon taxon_level_${taxon_level}">${taxon_name}</div>`;
    return response;
}
