/**
    SETTINGS CLASS
    Read and write settings (requested columns, sorting order)
    (Settings is instatiated in page_header.html)

    @abstract
*/
class Settings {
    field_dict = []

    // do not show these columns
    skip = ['dbid', 'description_en', 'sourcefile', 'endfrequency', 'startfrequency', 'start_position', 'end_position', 'starttimeinsec', 'endtimeinsec'];

    // total number of fields
    length = 0;

    // default columns selected
    checked_defaults = ['species', 'locality', 'duration', 'recording_date', 'description', 'sound_type', 'collection', 'usage_permission'];

    // always selected (cannot be deselected)
    always_on = ['species'];

    /**
    Called in the Django template for the settings modal dialog
    when adding a field to this settings object.
    */
    push(key) {
        if (!this.skip.includes(key)) {
            var value = key;
            if (translations[locale].hasOwnProperty(key))
            value = translations[locale][key];
            this.field_dict[value] = key;
        }
    }

    /**
    Do not sort by default, keep order as in model.

    Sorts the form fields in the the settings modal dialog
    according to their translated string.
    Call this after adding all fields in template,
    but before outputting each form field.

    param apply: boolean sort or not (default: no sort)
    */
    sort(apply = false) {
        if (apply) {
            // sorted translations, using DE collation by default (for correctly sorting Umlauts)
            this.field_tr = Object.keys(this.field_dict).sort(
                (a, b) => a.localeCompare(b, "de", { ignorePunctuation: true })
            );
        } else {
            this.field_tr = Object.keys(this.field_dict)
        }
        // total number of fields
        this.length = Object.keys(this.field_dict).length;
    }

    /**
    Called inside each column to draw the corresponding checkboxes.
    key = translation, value = internal name of property,
    e.g. key="Ort", value="locality"
    (as list is sorted by translation, not by property name)
    */
    draw(start, end) {
        for ( var i = start; i < end; i++ ) {
            var translation = this.field_tr[i];
            var field_name = this.field_dict[translation];
            var checked = (this.checked.includes(field_name) || this.always_on.includes(field_name))? "checked":"";
            var disabled = this.always_on.includes(field_name)? "disabled":"";
            document.write(`
                <input type="checkbox" id="${field_name}" name="${field_name}" ${checked} ${disabled}/>
                <label for="${field_name}">${translation}</label>
                <br/>
            `);
        }
    }

    reload() {
        // reload column settings
        for ( var i = 0; i < this.length; i++ ) {
            var translation = this.field_tr[i];
            var field_name = this.field_dict[translation];
            var checked = (this.checked.includes(field_name) || this.always_on.includes(field_name))? "checked":"";
            document.getElementById(field_name).checked = checked;
        }
        // reload not_downloadable checkbox
        document.getElementById('show_not_downloadable_chx').checked = this.get_show_not_downloadable();
    }

    /**
    Called from the settings dialog:
        get the requested columns from the settings modal dialog and save them.
    Called when clicking on column headers:
        get the sorting of the columns and save them.
    */
    write() {
        var boxes = document.querySelectorAll("#idModal input[type=checkbox]");
        var checked = []
        for (var i = 0; i < boxes.length; i++)
            if (boxes[i].checked)
                checked.push(boxes[i].id)
        if (checked.length > 0)
        this.checked = checked;
        this.set(checked)

        // set the value of the checkbox
        var show_not_downloadable = document.getElementById('show_not_downloadable_chx').checked;
        this.set_show_not_downloadable(show_not_downloadable);

        // set the value of order and sort
        /*
        var order = getOrderParam(); // defined in results_table.js
        var sort = getSortParam();  // defined in results_table.js
        // sorting direction is expressed as a sign, i.e. '-' for desc
        for (var i = 0; i < order.length; i++) {
            if (sort[i].toLowerCase() == 'desc')
                order[i] = '-' + order[i];
        }
        this.set_order(order);
        */
        // reload the page with the updated "requested" (columns) param
        var url = new URL(window.location);
        url.searchParams.set('requested', this.get() );
        url.searchParams.set('show_not_downloadable', show_not_downloadable );
        /*
        this.get_order();
        url.searchParams.set('order_by', this.order);
        url.searchParams.set('sort', this.sort);
        */
        window.location = url;
    }

    // ABSTRACT METHODS

    /**
    Reset requested columns to default
    @abstract
    */
    clear() {
        throw new Error('Abstract method');
    }

    /**
    Load requested columns
    @abstract
    */
    get() {
        throw new Error('Abstract method');
    }

    /**
    Save the complete basket to local storage if anonymous or guest user,
    from database if logged-in user.
    param checked: array of requested column names
    @abstract
    */
    set(checked) {
        throw new Error('Abstract method');
    }

    /**
    Save the value of the "Display entries without downloadable file" checkbox
    param var: boolean value of the checked attribute, called from the write() method
    @abstract
    */
    set_show_not_downloadable(val) {
        throw new Error('Abstract method');
    }

    /**
    Read the value of the "Display entries without downloadable file" parameter
    Called in the list_settings.html template.
    @returns: boolean
    */
    get_show_not_downloadable() {
        throw new Error('Abstract method');
    }

    /**
    Save the names of the columns by which to order the results in the UI.
    Sorting direction is expressed as a sign,
    e.g. ["-result_date", "collection"] stands for
    order by result_date descending and collection ascending.
    */
    set_order(order) {
        throw new Error('Abstract method');
    }

    /**
    Get the column names used for ordering the results
    If signed (default: false): Sorting direction is expressed as a sign,
    e.g. ["-result_date", "collection"] stands for
    order by result_date descending and collection ascending.
    */
    get_order(signed=false) {
        throw new Error('Abstract method');
    }
}

class DBSettings extends Settings {
    constructor(username, csrf_token) {
    /**
    Constructs a settings object for this user.
    Note that users are identified by name and not by id,
    as Django keeps its own user ids in a separate table.
    Anonymous and 'guest' users should use the LocalSettings class instead.
    */
        super();

        /** User name of logged-in user.
        Don't use user_id here, as Django manages its own user ids */
        this.username = username;

        /** Token for POST requests*/
        this.csrf_token = csrf_token;

        this.get();
        this.sort();
    }

    /** overrides inherited method */
    get() {
        let resp = null;
        $.ajax({
                url: '/search/settings.json',
                method: 'GET',
                async: false
        }).done (function(response){
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            } else {
                if (response.result_fields)
                    resp = response.result_fields;
            }
        });
        this.checked = resp;

        // the backend returns a serialized JSON array,
        // that has to be cleaned-up before being passed to JS
        if (this.checked && this.checked != "[]" && this.checked != "species") {
            this.checked = this.checked.substring(1,this.checked.length-1)  // remove enclosing brackets from JSON before parsing in JS
            this.checked = this.checked.replaceAll('"', '')  // drop quotes around object names
            this.checked = this.checked.replaceAll(' ', '')  // drop white speces
            this.checked = this.checked.split(',');
        } else {
            this.checked = this.checked_defaults;
        }
        return this.checked;
    }

    /** overrides inherited method */
    set(checked) {
        let settings_contents = JSON.stringify(checked);
        $.ajax({
                url: '/search/settings.json',
                data: {
                    'contents': settings_contents,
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
                url: '/search/settings.json',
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
            } else {
                this.checked = this.checked_defaults;
            }
        });
        // reload the page with the updated "requested" param
        var url = new URL(window.location);
        url.searchParams.set('requested', this.get());
        window.location = url;
    }

    /** overrides inherited method */
    set_show_not_downloadable(val) {
        let settings_contents = JSON.stringify(val);
        $.ajax({
                url: '/search/settings.json',
                data: {
                    'show_not_downloadable': settings_contents,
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
    get_show_not_downloadable() {
        let resp = false;
        $.ajax({
                url: '/search/settings.json?get=show_not_downloadable',
                method: 'GET',
                async: false
        }).done (function(response){
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            } else {
                if (response.show_not_downloadable)
                    resp = response.show_not_downloadable;
            }
        });
        return resp;
    }

    /** overrides inherited method */
    set_order(val) {
    return;
        let settings_order = JSON.stringify(val);
        $.ajax({
                url: '/search/settings.json',
                data: {
                    'order': settings_order,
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
    get_order(signed=false) {
    return;
        let resp = false;
        $.ajax({
                url: '/search/settings.json?get=order',
                method: 'GET',
                async: false
        }).done (function(response){
            if(response['Error']) {
                let error_msg = translations[locale][response['Error']];
                alert(error_msg);
            } else {
                if (response.order)
                    resp = response.order;
            }
        });
        return resp;
    }
}

/**
    A Settings store for anonymous and guest users, that uses browser local storage.
*/
class LocalSettings extends Settings {
    constructor() {
        super();
        this.get();
        this.sort();
    }

    /** overrides inherited method */
    set(checked) {
        localStorage.setItem("result_fields", checked);
    }

    /** overrides inherited method */
    set_show_not_downloadable(val) {
        localStorage.setItem("show_not_downloadable", val);
    }

    /** overrides inherited method */
    get_show_not_downloadable() {
        var setValue = localStorage.getItem("show_not_downloadable");
        if (setValue === null) setValue = 'false';
        var isTrueSet = (setValue.toLowerCase() === 'true');
        return isTrueSet;
    }

    /** overrides inherited method */
    clear() {
        localStorage.setItem("result_fields", this.checked_defaults);
        localStorage.setItem("show_not_downloadable", false);
        // reload the page with the updated "requested" param
        var url = new URL(window.location);
        url.searchParams.set('requested', this.get());
        window.location = url;
    }

    /** overrides inherited method for (var i = 0; i < order.length; i++) {
            if (sort[i].toLowerCase == 'desc')
                order[i] = '-' + order[i];
        }*/
    get() {
        this.checked = localStorage.getItem("result_fields");
        if (this.checked && this.checked != "species") {
            this.checked = this.checked.split(',');
        } else {
            this.checked = this.checked_defaults;
        }
        return this.checked;
    }

    /** overrides inherited method */
    set_order(order) {
        localStorage.setItem("order", order);
    }

    /** overrides inherited method */
    get_order(signed=false) {
        if (signed) throw new Error('Not implemented');

        this.order = localStorage.getItem("order");
        if (this.order && this.order != "") {
            this.order = this.order.split(',');
            this.sort = [];
            for (var i = 0; i < this.order.length; i++) {
                if (order[i].startsWith('-')) this.sort.push('desc');
                else this.sort.push('asc');
            }
        } else {
            this.order = DEFAULT_ORDER; // defined in results_table.js
            this.sort = DEFAULT_SORT;
        }
        return this.order;
    }
}
