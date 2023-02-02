/* Reads and writes uid's of recordings
to the basket in local storage */
class Basket {

    /**
    Checks whether the basket is empty
    returns: boolean
    */
    is_empty() {
        let storage = this.get();

        if (storage && storage.length > 0 ) {
            return false;
        } else {
            return true;
        }
    }

    /**
    Counts elements in basket
    returns: int
    */
    count() {
        let storage = this.get();
        if (storage) {
            return storage.length;
        } else {
            return 0;
        }
    }

    /**
    Read the basket from local storage
    returns array of uid's of recordings
    */
    get() {
        let storage = localStorage.getItem('basket');
        if (storage) {
            return localStorage.getItem('basket').split(',');
        }
    }

    /**
    Save the complete basket to local storage
    param values: array of uid's of recordings
    */
    set(values) {
        localStorage.setItem('basket', values);
    }

    /**
    Test whether a recording is already in the basket
    param uid: unique_identifier of a recording
    returns boolean
    */
    includes(uid) {
        let storage = this.get();
        if (storage) {
            return storage.includes(uid);
        } else {
            return false;
        }
    }

    /**
    Write a uid to basket
    param uid: unique_identifier of a recording
    */
    write(uid) {
        let storage = this.get();
        if (!storage) {
            storage = [uid];
        } else if (!storage.includes(uid)) {
            storage.push([uid]);
        }
        this.set(storage);
    }

    /**
    Delete a uid to basket
    param uid: unique_identifier of a recording
    */
    delete(uid) {
        let storage = this.get();
        if (storage && storage.includes(uid)) {
            storage.splice( storage.indexOf(uid), 1 );
        }
        this.set(storage);
    }

    /**
    Delete all entries from basket
    */
    clear() {
        this.set([]);
    }
}

// instantiate a Basket object
let basket = new Basket();

/* Initialize the basket button in the page header */
document.addEventListener("DOMContentLoaded", () => {
    update_basket_button();
});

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

/**
    Initialize the basket checkboxes on the
    RESULTS LIST PAGE
*/
var all_checked = false;
document.addEventListener("DOMContentLoaded", () => {

    // get all checkboxes on a results table
    var checkboxes = document.querySelectorAll('.results-wrapper [name="basket_check"]')
    // toggle button
    var toggle_button = document.getElementById('add_all_to_basket');

    /**
    Save a single checkbox to basket (or remove it)
    param element: a checkbox DOM element
    */
    function save_checkbox(element) {
        /* the recording unique identifier for this checkbox */
        let uid = element.value;
        /* use the global basket object to write to local storage */
        if (element.checked) {
            basket.write(uid);
        } else {
            basket.delete(uid);
        }
        update_basket_button();
    }

    checkboxes.forEach(function(element) {
        // toggle on page load the checkboxes already in basket
        if ( basket.includes(element.value) ) {
            element.checked = true;
        }
        // add click event on checkboxes
        element.addEventListener('click', function() {
            save_checkbox(element);
        });
    });

    if (toggle_button) {
        // add click event on toggle button
        toggle_button.addEventListener('click', function() {
            all_checked = !all_checked;

            // toggle all checkboxes on page
            checkboxes.forEach(function(element) {
                element.checked = all_checked;
                save_checkbox(element);
            });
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

/* open basket page */
function open_basket() {
    // pass basket contents as GET parameter to backend
    window.location.href = `/search/basket.html?basket=${basket.get().join(',')}`;
}

/** Called on basket page when removing a recording from the basket. */
function remove_from_basket() {

}

/**
    Initialize the basket checkboxes on the
    BASKET PAGE
*/
document.addEventListener("DOMContentLoaded", () => {

});
