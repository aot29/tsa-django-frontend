document.addEventListener("DOMContentLoaded", () => {
    initSpecies();
});

function initSpecies() {
    $('#search_species').show();
    $('#browse_taxa').hide();
}

/*
Called when the tree is initialized. 
Calling taxon.json without any parameters returms a list of taxon classes
*/
function initTaxa() {
    $('#search_species').hide();
    $('#browse_taxa').show();
    
    $.ajax('/search/taxon.json', {success: drawTree});
}

/* 
Called when click on + in tree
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

    $.ajax(
        taxon_url.href, { 'success': drawTree}
    );
}

/* 
Called when click on + in tree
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
            if (!data[taxon]) {
                html += makeTaxonEl(taxon, taxon_level, false);
            } else {
                html += makeTaxonEl(taxon, taxon_level, true);
                children_data = data[taxon];
                if (level[taxon_level+1] == 'species')
                    html += drawSpecies(children_data);
                else
                    html += drawTaxon(children_data, taxon_level+1);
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
            html += makeLeafEl(taxon);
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
function makeTaxonEl(taxon_name, taxon_level, opened) {
    if (!opened) {
        // taxon is 'closed', i.e. has no children in the JSON returned from the server
        response = `<div class="taxon taxon_level_${taxon_level}">
            <i class="fa fa-plus-square-o" onClick="openTaxon('${taxon_level}', '${taxon_name}')"></i>
            ${taxon_name}
        </div>`;
    } else {
        // taxon is 'opened'
        response = `<div class="taxon taxon_level_${taxon_level}">
            <i class="fa fa-minus-square-o" onClick="closeTaxon('${taxon_level}', '${taxon_name}')"></i>
            ${taxon_name}
        </div>`;
    }
    return response;
}
/*
Draws a HTML element for a single species.
species_name: string name of a taxon, e.g. 'Aves'
*/
function makeLeafEl(species_name) {
    var taxon_level = 4;
    response = `<div class="taxon taxon_level_${taxon_level}">
        ${species_name}
    </div>`;
    return response;
}

