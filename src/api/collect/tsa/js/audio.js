/* AUDIO PLAYER */
var playing = null;
var audioEl = null;
var btnEl = null // this one must be global, see handlePlayerError()

/**
Toggle play/pause for audio players in search result list.
audioId: string unique_identifier of the file
            when file ends, audioplayer triggers onEnded
            which calls this function without audioId
*/
function toggleAudio(audioId) {
    pauseAll();

    try {
        if (audioId != null && playing != audioId) {
            audioEl = $('#audio_' + audioId)[0];
            btnEl = $('#btn_' + audioId);

            // start playing
            audioEl.currentTime = 0;
            audioEl.play().catch(handlePlayerError);

            // toggle play /pause icon
            btnEl.removeClass('fa-play-circle');
            btnEl.addClass('fa-pause-circle');
            playing = audioId;

        } else {
            playing = null;
        }

    } catch(e) {
        handlePlayerError(e)
    }
}

function pauseAll() {
    // Pause all players
    $('audio').each(function() { this.pause()});
    $('.play-btn').each(function() {
        $(this).removeClass('fa-pause-circle');
        $(this).addClass('fa-play-circle');
    })
}

/*
Handle player errors, including those
in the scope of the callback promise.
That's why the btnEl has to be global.
*/
function handlePlayerError(e) {
    var message = (e == null)? 'Failed to open media': e.message;
    alert(message);
    console.log(message);
    pauseAll();
    if (btnEl)
        btnEl.addClass('hidden');
}

/* DOWNLOAD a file */
function downloadWAV(unique_identifier) {
    var url = new URL(window.location);
    url.pathname = "/download?unique_identifier=";
    document.location.href = url.href;
}

/* Initialize the audio player on the details page */
document.addEventListener("DOMContentLoaded", () => {
    // audio player element
    var audio_el = document.getElementById('audioplayer');
    var throbber_el = document.getElementById('throbber');
    if (audio_el && throbber_el) {
        audio_el.addEventListener('stalled', function() {
            // disable audio player while server is encoding mp3 file
            audio_el.style.pointerEvents = 'none';
            throbber_el.style.visibility = 'visible';
        });
        audio_el.addEventListener('canplay', function() {
            // enable audio player when pre-load is ready
            audio_el.style.pointerEvents = 'all';
            throbber_el.style.visibility = 'hidden';
        });
    }
});
