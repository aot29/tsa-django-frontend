/* change number of results on the map */
function map_max(el) {
    var url = new URL(window.location);
    url.searchParams.set('map_max', el.value);
    window.location.href = url.href;
}

/* set map max number of results input value */
document.addEventListener("DOMContentLoaded", () => {
    var url = new URL(window.location);
    var map_max = url.searchParams.get('map_max');
    if (!map_max || map_max=='') map_max = 200;
    $('#map_max').val(map_max);

});

/* Init search on map */
function initMap() {
    $('#searchByLocation').hide();
    $('#searchMap').show();
    drawMap();
}
/* Return to search by location*/
function initLocation() {
    $('#searchMap').hide();
    $('#searchByLocation').show();
}

mapIsInitialized = false;
function drawMap() {
    // only initialize map once
    if (mapIsInitialized) return;
    mapIsInitialized = true;

    // options for world map
    var mapOptions = {
        zoom: 1,
        center: [0, 0]
    }

    var map = createOSMMap(mapOptions);
    addMapControls(map);
}

function createOSMMap(mapOptions) {
    // Creating a map object
    var map = new L.map('map', mapOptions);
    var tileLayer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');
    map.addLayer(tileLayer);
    return map;
}

/**
AreaSelect by Jonatan Heyman.
Code: https://github.com/heyman/leaflet-areaselect/
Example: https://heyman.github.io/leaflet-areaselect/example/
MIT license
*/
function addMapControls(map) {
    var areaSelect = L.areaSelect({width:200, height:200});
    areaSelect.on("change", function() {
        var bounds = this.getBounds();
        alert(bounds.getSouthWest().lat +" "+ bounds.getSouthWest().lng);
        $("#map_sw_lat").val(bounds.getSouthWest().lat);
        $("#map_sw_lon").val(bounds.getSouthWest().lng);
        $("#map_ne_lat").val(bounds.getNorthEast().lat);
        $("#map_ne_lon").val(bounds.getNorthEast().lng);
    });
    areaSelect.addTo(map);

//    $("#remove").click(function() {
//        areaSelect.remove();
//    });

//    $("#setDimensions").click(function () {
//        areaSelect.setDimensions({width: $('.width').val(), height: $('.height').val()})
//    })
}
