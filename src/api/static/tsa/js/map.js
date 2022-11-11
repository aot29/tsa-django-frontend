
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
