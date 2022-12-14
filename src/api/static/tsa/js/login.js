// doesn't seem to work
// set language of login form action (as other parameters are passed in POST)
document.addEventListener("DOMContentLoaded", () => {
    var action = new URL($('#login_form').prop('action'));
    action.searchParams.set('language', locale); // "locale" comes from tsa.js
    $('#login_form').prop('action', action.href);
});