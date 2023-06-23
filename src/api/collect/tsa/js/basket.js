/**
    BASKET CLASS
    Reads and writes uid's of recordings
    (Basket is instatiated in page_header.html)

    @abstract
*/
class Basket {
    /**
    Keep a local copy of basket contents, to speed things up

    Always do basket.update() before calling any basket method.
    This to speed things up, as includes() is called
    for every checkbox in the results list
    */
    storage = null;

    update() {
        this.storage = this.get();
    }

    /**
    Checks whether the basket is empty
    returns: boolean
    */
    is_empty() {
        return this.count() > 0? false:true;
    }

    /**
    Counts elements in basket
    returns: int
    */
    count() {
        if (this.storage) {
            return this.storage.length;
        } else {
            return 0;
        }
    }

    /**
    Test whether a recording is already in the basket
    param uid: unique_identifier of a recording

    returns: boolean
    */
    includes(uid) {
        if (this.storage) {
            return this.storage.includes(uid);
        } else {
            return false;
        }
    }

    /**
    Write a uid to basket
    param uid: unique_identifier of a recording
    */
    write(uid) {
        if (this.is_empty()) {
            this.storage = [uid];
        } else if (!this.includes(uid)) {
            // check if download quota has been reached.
            // max_downloads is set in .env -> TSAView.py -> page_header.html
            // 0 stands for unlimited max_downloads
            if (this.storage.length < max_downloads || max_downloads == 0)
                this.storage.push(uid);
            else return false;
        }
        this.set(this.storage);
        return true;
    }

    /**
    Remove from basket. Called from "x" buttons on basket page.
    param uid: unique_identifier of a recording
    */
    delete(uid) {
        if (this.includes(uid)) {
            this.storage.splice(this.storage.indexOf(uid), 1);
        }
        this.set(this.storage);
        return true;
    }

    // ABSTRACT METHODS

    /**
    Read the basket from local storage if anonymous or guest user,
    from database if logged-in user.
    returns: array of uid's of recordings
    @abstract
    */
    get() {
        throw new Error('Abstract method');
    }

    /**
    Save the complete basket to local storage if anonymous or guest user,
    from database if logged-in user.
    param values: array of uid's of recordings
    @abstract
    */
    set(values) {
        throw new Error('Abstract method');
    }

    /**
    Delete all entries from basket
    @abstract
    */
    clear() {
        throw new Error('Abstract method');
    }
}

/**
    A Basket for logged-in users, that uses the DB for storage
*/
class DBBasket extends Basket {

    constructor(username, csrf_token) {
    /**
    Constructs a basket for this user.
    Note that users are identified by name and not by id,
    as Django keeps its own user ids in a separate table.
    Anonymous and 'guest' users should use the LocalBasket class instead.
    */
        super();

        /** User name of logged-in user.
        Don't use user_id here, as Django manages its own user ids */
        this.username = username;

        /** Token for POST requests*/
        this.csrf_token = csrf_token;
    }

    /** overrides inherited method */
    get() {
        let resp = null;
        $.ajax({
                url: '/search/basket.json',
                method: 'GET',
                async: false
        }).done (function(response){
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            } else {
                if (response.basket)
                    resp = response.basket;
            }
        });
        return resp;
    }

    /** overrides inherited method */
    set(values) {
        let basket_contents = JSON.stringify(values);
        $.ajax({
                url: '/search/basket.json',
                data: {
                    'contents': basket_contents,
                    'csrfmiddlewaretoken': this.csrf_token,
                },
                method: 'POST',
                async: false
        }).done (function(response){
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            }
        });
    }

    /** overrides inherited method */
    clear() {
        $.ajax({
                url: '/search/basket.json',
                data: {
                    'clear': true,
                    'csrfmiddlewaretoken': this.csrf_token,
                },
                method: 'POST',
                async: false
        }).done (function(response) {
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            }
        });
    }
}

/**
    A Basket for anonymous and guest users, that uses browser local storage.
*/
class LocalBasket extends Basket {

    /** overrides inherited method */
    get() {
        let storage = localStorage.getItem('basket');
        if (storage) {
            return localStorage.getItem('basket').split(',');
        } else {
            return [];
        }
    }

    /** overrides inherited method */
    set(values) {
        let basket_contents = JSON.stringify(values);
        localStorage.setItem('basket', values);
    }

    /** overrides inherited method */
    clear() {
        if (localStorage.getItem('basket')) {
            localStorage.removeItem('basket');
        }
    }
}

/*************************************************************
    Basket button
    in PAGE HEADER of all pages
**************************************************************/

function update_basket_button() {
    // main basket button
    var basket_button = document.getElementById("basket")

    if (!basket.is_empty()) {
        basket_button.classList.remove('disabled');
        basket_button.title = `${basket.count()} ${translations[locale]['full_basket']}`;
    } else {
        basket_button.classList.add('disabled');
        basket_button.title = translations[locale]['empty_basket'];
    }
}

/* open basket page */
function open_basket() {
    // pass basket contents as GET parameter to backend
    window.location.href = `/search/basket.html?basket=${basket.get().join(',')}&requested=${settings.get()}`;
}

document.addEventListener("DOMContentLoaded", () => {
    // call basket.update() before calling basket methods
    basket.update();

    // Initialize the basket button in the page header
    update_basket_button();

    // get settings
    settings.get();
});


/*************************************************************
    Initialize the basket checkboxes on the
    RESULTS LIST PAGE
**************************************************************/
var all_checked = false;
document.addEventListener("DOMContentLoaded", () => {
    // call basket.update() before calling basket methods
    basket.update();

    // get all checkboxes on a results table
    var checkboxes = document.querySelectorAll('[name="basket_check"]')
    // toggle button
    var toggle_button = document.getElementById('add_all_to_basket');

    function alertQuota() {
        let msg = translations[locale]['download_quota_reached'].replace("${max_downloads}", max_downloads);
        alert(msg);
    }

    /**
    Save a single checkbox to basket (or remove it)
    param element: a checkbox DOM element
    */
    function save_checkbox(element) {
        resp = false;
        /* the recording unique identifier for this checkbox */
        let uid = element.value;
        /* use the global basket object to write to local storage */
        if (element.checked) {
            resp = basket.write(uid);
        } else {
            resp = basket.delete(uid);
        }
        update_basket_button();
        return resp;
    }

    checkboxes.forEach(function(element) {
        // toggle on page load the checkboxes already in basket
        if ( basket.includes(element.value) ) {
            element.checked = true;
        }
        // add click event on checkboxes
        element.addEventListener('click', function() {
            if (!save_checkbox(element)) {
                alertQuota();
                element.checked = false;
            }
        });
    });

    if (toggle_button) {
        // add click event on toggle button
        toggle_button.addEventListener('click', function() {
            all_checked = !all_checked;

            // toggle all checkboxes on page
            var skiped = false;
            checkboxes.forEach(function(element) {
                element.checked = all_checked;
                if (!save_checkbox(element)) {
                    skiped = true;
                    element.checked = false;
                }
            });
            if (skiped) {
                alertQuota();
                all_checked = false;
            }
            // toggle button icon and popup text
            if (all_checked) {
                toggle_button.title = translations[locale]['remove_all_from_basket'];
                toggle_button.innerHTML = '<i class="fa fa-times"></i>';
            } else {
                toggle_button.title = translations[locale]['add_all_to_basket'];
                toggle_button.innerHTML = '<i class="fa fa-check"></i>';
            }
        });
        // set initial popup text on toggle button
        toggle_button.title = translations[locale]['add_all_to_basket'];
    }
});

/** Leave basket page and return to previous page */
function return_from_basket() {
    // settings may have been changed in the basket
    // so update the query parameters before re-opening the search results page
    // do not update "order_by" and "sort", but definitely update "requested" columns
    let last_search_params = localStorage.getItem("last_search_params");

    if (last_search_params) {
        let splits = last_search_params.split('&')
        let new_search_params = [];
        splits.forEach((split, i) => {
            if (split.includes('requested')) return;
            new_search_params.push(split);
        });
        new_search_params.push(`requested=${settings.get()}`);
        new_search_params = new_search_params.join('&');

        window.location.href = `/search/query.html?${new_search_params}`;
    } else {
        window.location.href = `/search/query.html`;
    }
}

/*************************************************************
    Initialize the basket checkboxes and buttons
    on the BASKET PAGE
**************************************************************/
document.addEventListener("DOMContentLoaded", () => {
    // call basket.update() before calling basket methods
    basket.update();

    // "remove from basket" buttons on the basket page
    var basket_removes = document.querySelectorAll('.basket-wrapper [name="basket_remove"]')
    basket_removes.forEach(function(element) {
        element.addEventListener('click', function() {
            // read the recordings unique_identifier stored as "value" attribute of the remove button
            let uid = element.getAttribute('value');
            basket.delete(uid);
            // reload the basket (required for pagination)
            open_basket();
        });
    });

    /** close basket, return to search */
    let close_basket_button = document.getElementById('close_basket_button');
    if (close_basket_button) {
        close_basket_button.addEventListener('click', function() {
            // read last search params from local storage, set in results_table.js
            return_from_basket();
        });
    }

    /** clear basket button, return to search */
    let clear_basket_button = document.getElementById('clear_basket_button');
    if (clear_basket_button) {
        clear_basket_button.addEventListener('click', function() {
            basket.clear();
            return_from_basket();
        });
    }


    /** Enable / disable download button */
    /*
    let download_button = document.getElementById('download_basket_button');
    function toggle_download_button() {
        if (download_button) {
            if (
                document.querySelectorAll('.basket-wrapper [name="metadata_format"]:checked').length > 0
                ||
                document.querySelectorAll('.basket-wrapper [name="audio_format"]:checked').length > 0
            ) {
                download_button.classList.remove('disabled')
                download_button.disabled = false;
            } else {
                download_button.classList.add('disabled')
                download_button.disabled = true;
            }
        }
    }

    // Enable / disable download button when download format selected
    let metadata_format_buttons = document.querySelectorAll('.basket-wrapper [name="metadata_format"]');
    if (metadata_format_buttons) {
        metadata_format_buttons.forEach(function(element) {
            element.addEventListener('click', function() {
                toggle_download_button();
            });
        });
    }
    let audio_format_buttons = document.querySelectorAll('.basket-wrapper [name="audio_format"]');
    if (audio_format_buttons) {
        audio_format_buttons.forEach(function(element) {
            element.addEventListener('click', function() {
                toggle_download_button();
            });
        });
    }
    */
    /* onsubmit action called before form is submitted */
    let basket_form = document.getElementById('basket_form');
    if (basket_form) {
        basket_form.addEventListener('submit', function() {
            // Update the hidden field to latest contents of basket
            let hidden_field = document.getElementById('hidden_basket');
            if (hidden_field) {
                hidden_field.value = basket.get().join(',');
            }
            // Update the "requested" field to requested columns (as set in settings)
            // used by download "CSV (only requested columns)" option
            hidden_field = document.getElementById('hidden_requested');
            if (hidden_field) {
                hidden_field.value = settings.get();
            }
            // Update the "order_by" field to requested columns (as set in settings)
            // used by download "CSV (only requested columns)" option
/*            hidden_field = document.getElementById('hidden_order');
            if (hidden_field) {
                let url = new URL(window.location);
                let order = url.searchParams.get('order_by');
                hidden_field.value = order;
            }
            hidden_field = document.getElementById('hidden_sort');
            if (hidden_field) {
                let sort = url.searchParams.get('sort');
                hidden_field.value = sort;
            }
*/
        });
    }
});
