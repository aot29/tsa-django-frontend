document.addEventListener("DOMContentLoaded", () => {
    // doesn't seem to work
    // set language of login form action (as other parameters are passed in POST)
    var action = new URL($('#login_form').prop('action'));
    action.searchParams.set('language', locale); // "locale" comes from tsa.js
    $('#login_form').prop('action', action.href);

    /* onsubmit action called before form is submitted */
    let login_form = document.getElementById('login_form');
    if (login_form) {
        login_form.addEventListener('submit', function() {
            // cleanup local storage
            localStorage.removeItem("last_search_params");
            localStorage.removeItem("page_num");
            localStorage.removeItem("page_result_ids");
            localStorage.removeItem("total_pages");
            // but leave "basket" and "result_fields"
        });
    }
});
