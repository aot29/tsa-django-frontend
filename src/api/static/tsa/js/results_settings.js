/*
Put the names of the form fields together with their translation
into a dict-like javascript object, then sort by their translation
*/
function Settings() {
  this.field_dict = []

  // do not show these columns
  this.skip = ['dbid', 'description_en', 'sourcefile', 'endfrequency', 'startfrequency'];

  // total number of fields
  this.length = 0;

  // default columns selected
  this.checked_defaults = ['species', 'locality', 'duration', 'recording_date', 'description', 'sound_type', 'usage_permission'];

  // always selected (cannot be deselected)
  this.always_on = ['species'];

  /**
  Called in the Django template for the settings modal dialog
  when adding a field to this settings object.
  */
  this.push = function(key) {
    if (!this.skip.includes(key)) {
      var value = key;
      if (translations[locale].hasOwnProperty(key))
        value = translations[locale][key];
      this.field_dict[value] = key;
    }
  }

  /**
  Sorts the form fields in the the settings modal dialog
  according to their translated string.
  Call this after adding all fields in template,
  but before outputting each form field.
  */
  this.sort = function() {
    // do not sort, keep order as in model
    // sorted translations, using DE collation by default (for correctly sorting Umlauts)
    //this.field_tr = Object.keys(this.field_dict).sort(
    //                    (a, b) => a.localeCompare(b, "de", { ignorePunctuation: true })
    //                );
    this.field_tr = Object.keys(this.field_dict)
    // total number of fields
    this.length = Object.keys(this.field_dict).length;
  }

  /**
  Called inside each column to draw the corresponding checkboxes.
  key = translation, value = internal name of property,
  e.g. key="Ort", value="locality"
  (as list is sorted by translation, not by property name)
  */
  this.draw = function(start, end) {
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

  /**
  Get the checked boxes from the modal dialog
  and save them in the local storage.
  */
  this.save = function() {
    var boxes = document.querySelectorAll("#idModal input[type=checkbox]");
    var checked = []
    for (var i = 0; i < boxes.length; i++)
      if (boxes[i].checked)
        checked.push(boxes[i].id)
    if (checked.length > 0)
      this.checked = checked;
    localStorage.setItem("result_fields", checked);

    // reload the page with the updated "requested" param
    var url = new URL(window.location);
    url.searchParams.set('requested', this.load() );
    window.location = url;
  }

  // reset checkboxes to default
  this.reset = function() {
    localStorage.setItem("result_fields", this.checked_defaults);
    // reload the page with the updated "requested" param
    var url = new URL(window.location);
    url.searchParams.set('requested', this.load() );
    window.location = url;
  }

  /** load checked boxes from local storage */
  this.load = function() {
    this.checked = localStorage.getItem("result_fields");
    if (this.checked && this.checked != "species") {
      this.checked = this.checked.split(',');
    } else {
      this.checked = this.checked_defaults;
    }
    return this.checked;
  }

}
