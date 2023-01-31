/* Initialize the basket checkboxes on the results list page */
var all_checked = false;
document.addEventListener("DOMContentLoaded", () => {
    // instantiate a Basket object
    var basket = new Basket();

    // get all checkboxes on a results table
    var checkboxes = document.querySelectorAll('[name="basket"]')

    // checkbox events
    checkboxes.forEach(function(element) {
        element.addEventListener('click', function() {
            /* the recording unique identifier for this checkbox */
            var uid = element.value;
            if (element.checked) {
                basket.write(uid);
            } else {
                basket.delete(uid);
            }
        });
    });

    // toggle button events
    if ( $('#add_all_to_basket') ) {
        // add toggle function
        $('#add_all_to_basket').on('click', function() {
            all_checked = !all_checked;

            // toggle all checkboxes on page
            checkboxes.forEach(function(element) {
                /* the recording unique identifier for this checkbox */
                element.checked = all_checked;
                var uid = element.value;
                if (element.checked) {
                    basket.write(uid);
                } else {
                    basket.delete(uid);
                }
            });
            // toggle button icon and popup text
            if (all_checked) {
                $('#add_all_to_basket').attr('title', translations[locale]['remove_all_from_basket']);
                $('#add_all_to_basket').html('<i class="fa fa-times"></i>');
            } else {
                $('#add_all_to_basket').attr('title', translations[locale]['add_all_to_basket']);
                $('#add_all_to_basket').html('<i class="fa fa-check"></i>');
            }
        });
        // set text and popup text on buttons and checkboxes
        $('#add_all_to_basket').attr('title', translations[locale]['add_all_to_basket']);
    }
});

function basket_click_handler(element) {
}

/* Reads and writes uid's of recordings
to the basket in local storage */
function Basket() {

    /**
    Read the basket from local storage
    returns array of uid's of recordings
    */
    this.get = function() {
        return localStorage.getItem('basket').split(',');
    }

    /**
    Save the complete basket to local storage
    param values: array of uid's of recordings
    */
    this.set = function(values) {
        localStorage.setItem('basket', values);
    }

    /** Write a uid to basket */
    this.write = function(uid) {
        basket = this.get();
        if (!basket) {
            basket = [uid];
        } else if (!basket.includes(uid)) {
            basket.push([uid]);
        }
        this.set(basket);
    }

    /** Delete a uid to basket */
    this.delete = function(uid) {
        basket = this.get();
        if (basket && basket.includes(uid)) {
            basket.splice( basket.indexOf(uid), 1 );
        }
        this.set(basket);
    }
}
