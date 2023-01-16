/**
    Display the link to the previous result
    on the details page (if applicable)
*/
function Page_Navigator() {
    this.page_result_ids = localStorage.getItem("page_result_ids").split(',');

    /**
    Find the given id in the list of ids from latest result page
    id: string, unique_identifier of a recording
    returns:
        * null when not found
        * int: index of id in list in latest result page
    */
    this.find = function(id) {
        // page_result_ids is set in results_table.js
        // page result id is not set when
        // accessing the details page through a direct link
        if (!this.page_result_ids) return null;

        found = false;
        for(var i = 0; i < this.page_result_ids.length; i++) {
            if (id == this.page_result_ids[i]) {
                found = true;
                break;
            }
        }
        // this may happen when the entry is deleted
        if (!found) return null;
        else return i;
    }

    /** Get the unique identifier of the previous page to the given page id */
    this.get_previous = function(current_id) {
        var idx = this.find(current_id);
        // not first entry of the list, as no previous result in that case
        if (!idx) return null;
        else return this.page_result_ids[idx - 1]
    }

    /** Get the unique identifier of the next page to the given page id */
    this.get_next = function(current_id) {
        var idx = this.find(current_id);
        // not last entry of the list, as no next result in that case
        if (idx == this.page_result_ids.length) return null;
        else return this.page_result_ids[idx + 1]
    }
}


document.addEventListener("DOMContentLoaded", () => {
    if (document.getElementById('details')) {
        var page_navigator = new Page_Navigator();
        var url = new URL(window.location);
        var current_id = url.searchParams.get('unique_identifier');

        // link to previous page
        var prev_el = document.getElementById('prev');
        if (prev_el) {
            var prev_id = page_navigator.get_previous(current_id);
            if (prev_id) {
                var link = `/search/showdetails.html?unique_identifier=${prev_id}&language=${locale}`;
                prev_el.innerHTML = `<a href="${link}"><span i18n-key="previous">&lt; Previous</span></a>`;
            }
        }

        // link back to search
        var back_el = document.getElementById('back_to_search');
        if (back_el) {
            var last_search_params = localStorage.getItem('last_search_params');
            if (last_search_params) {
                var url = `/search/query.html?${last_search_params}`;
                back_el.innerHTML =
                    `<a href="${url}"><span i18n-key="back_to_list">Back to results list</span></a>`;
            }
        }

        // link to next page
        var next_el = document.getElementById('next');
        if (next_el) {
            var next_id = page_navigator.get_next(current_id);
            if (next_id) {
                var link = `/search/showdetails.html?unique_identifier=${next_id}&language=${locale}`;
                next_el.innerHTML = `<a href="${link}"><span i18n-key="previous">Next &gt;</span></a>`;
            }
        }
    }
});
