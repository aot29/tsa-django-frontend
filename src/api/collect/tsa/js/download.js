document.addEventListener("DOMContentLoaded", () => {
    /** Enable / disable download button */
    let download_button = document.getElementById('download_button');
    function toggle_download_button() {
        if (download_button) {
            if (
                document.querySelectorAll('[name="metadata_format"]:checked').length > 0
                ||
                document.querySelectorAll('[name="audio_format"]:checked').length > 0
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
    let metadata_format_buttons = document.querySelectorAll('[name="metadata_format"]');
    if (metadata_format_buttons) {
        metadata_format_buttons.forEach(function(element) {
            element.addEventListener('click', function() {
                toggle_download_button();
            });
        });
    }
    let audio_format_buttons = document.querySelectorAll('[name="audio_format"]');
    if (audio_format_buttons) {
        audio_format_buttons.forEach(function(element) {
            element.addEventListener('click', function() {
                toggle_download_button();
            });
        });
    }

});
