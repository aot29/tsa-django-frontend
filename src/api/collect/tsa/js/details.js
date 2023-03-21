/**
    Display the link to the previous and next results
    on the details page (if applicable)
*/
function Page_Navigator() {
    // stored in results_table.js
    this.last_search_params = localStorage.getItem('last_search_params')
    // these vales are stored by the search results page in results_table.js
    if ("page_result_ids" in localStorage)
        this.page_result_ids = localStorage.getItem("page_result_ids").split(',');
    else
        this.page_result_ids = []
    // these vales are stored by the search results page in pager.html
    this.total_pages = Number(localStorage.getItem("total_pages"));
    this.page_num = Number(localStorage.getItem("page_num"));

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

    /**
    Is there a previous result? on the paginated page or the previous?
    Returns: boolean
    */
    this.has_prev = function(current_id) {
        var idx = this.find(current_id);

        // not first entry of the id list of this page
        if (idx != 0)
            return true;

        // there are more pages (page count starts at 1)
        else if (this.page_num > 1)
            return true;

        // no more search results
        else
            return false;
    }

    /** Get the unique identifier of the previous page to the given page id */
    this.get_prev = function(current_id) {
        var idx = this.find(current_id);

        if (!this.has_prev(current_id)) {
            return null;

        // prev result in results page
        } else if (this.page_result_ids[idx - 1]) {
            return this.page_result_ids[idx - 1];

        // load last result of previous results page
        } else {
            this._get_prev_paginator();
        }
    }

    /**
    Is there a next result? on the paginated page or the next?
    Returns: boolean
    */
    this.has_next = function(current_id) {
        var idx = this.find(current_id);

        // not last entry of the id list of this page
        if (idx < this.page_result_ids.length-1)
            return true;

        // there are more pages (page count starts at 1)
        else if (this.page_num < this.total_pages)
            return true;

        // no more search results
        else
            return false;
    }

    /** Get the unique identifier of the next page to the given page id */
    this.get_next = function(current_id) {
        var idx = this.find(current_id);

        if (!this.has_next(current_id)) {
            return null;

        // next result in results page
        } else if (this.page_result_ids[idx + 1]) {
            return this.page_result_ids[idx + 1];

        // load first result of next results page
        } else {
            this._get_next_paginator();
        }
    }

    this._get_next_paginator = function() {
        // do an ajax call to the json API
        // with page parameter set to next page
        var url = new URL(window.location);
        url.pathname = '/search/query.json';
        url.search = this.last_search_params;
        var new_page_num = this.page_num + 1;
        url.searchParams.set('page', new_page_num);
        $.get(url,
            /**
            Load the next paginated results from server,
            update the local storage params
            */
            function(data, status) {
                // update the current paginated results page
                localStorage.setItem('page_num', new_page_num);
                // update the id's of the results for the current paginated results page
                page_result_ids = []
                for (var i=0; i<data.length; i++) {
                    page_result_ids.push(data[i].unique_identifier)
                }
                localStorage.setItem('page_result_ids', page_result_ids);

                // load first result of the next paginated page
                var page_navigator = new Page_Navigator();
                page_navigator.load_page_by_id(page_result_ids[0]);
            }
        );
    }

    this._get_prev_paginator = function() {
        // do an ajax call to the json API
        // with page parameter set to next page
        var url = new URL(window.location);
        url.pathname = '/search/query.json';
        url.search = this.last_search_params;
        var new_page_num = this.page_num - 1;
        url.searchParams.set('page', new_page_num);
        $.get(url,
            /**
            Load the next paginated results from server,
            update the local storage params
            */
            function(data, status) {
                // update the current paginated results page
                localStorage.setItem('page_num', new_page_num);
                // update the id's of the results for the current paginated results page
                page_result_ids = []
                for (var i=0; i<data.length; i++) {
                    page_result_ids.push(data[i].unique_identifier)
                }
                localStorage.setItem('page_result_ids', page_result_ids);

                // load last result of the previous paginated page
                var last_idx = page_result_ids.length - 1;
                var page_navigator = new Page_Navigator();
                page_navigator.load_page_by_id(page_result_ids[last_idx]);
            }
        );
    }

    /** Loads a details page by unique_identifier */
    this.load_page_by_id = function(unique_id) {
        var url = new URL(window.location);
        url.searchParams.set('unique_identifier', unique_id);
        location.href = url;
    }
}

/**
Called on click on "previous" button
Loads the previous details page.
*/
function load_prev_page(current_id) {
    var page_navigator = new Page_Navigator();
    var prev_id = page_navigator.get_prev(current_id);
    if (prev_id) {
        page_navigator.load_page_by_id(prev_id);
    }
}

/**
Called on click on "next" button
Loads the next details page.
*/
function load_next_page(current_id) {
    var page_navigator = new Page_Navigator();
    var next_id = page_navigator.get_next(current_id);

    if (next_id) {
        page_navigator.load_page_by_id(next_id);
    }
}

document.addEventListener("DOMContentLoaded", () => {
    if (document.getElementById('details')) {
        var url = new URL(window.location);

        // if not coming from a search results page, do not show prev/back buttons
        if (!url.searchParams.get('from_search')) return;

        var page_navigator = new Page_Navigator();
        var current_id = url.searchParams.get('unique_identifier');

        // previous result button
        var prev_el = document.getElementById('prev');
        if (page_navigator.has_prev(current_id)) {
            var prev_label = "";
            if (window.innerWidth > 800) {
                prev_label = translations[locale]['previous'];
            }
            prev_el.innerHTML = `<button class="btn btn-link" onclick="load_prev_page('${current_id}')">&lt; ${prev_label}</button>`;
        }

        // link back to search
        var back_el = document.getElementById('back_to_search');
        if (back_el) {
            if (page_navigator.last_search_params) {
                var url = `/search/query.html?${page_navigator.last_search_params}`;
                var back_label = translations[locale]['back_to_list'];
                back_el.innerHTML =
                    `<a href="${url}" class="btn btn-link">${back_label}</a>`;
            }
        }

        // next result button
        var next_el = document.getElementById('next');
        if (page_navigator.has_next(current_id)) {
            var next_label = "";
            if (window.innerWidth > 800) {
                next_label = translations[locale]['next'];
            }
            next_el.innerHTML = `<button class="btn btn-link" onclick="load_next_page('${current_id}')">${next_label} &gt;</button>`;
        }
    }
});
