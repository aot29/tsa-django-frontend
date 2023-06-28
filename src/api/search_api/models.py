# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

class Main(models.Model):
    # had to set id as primary key in system, so foreign key is not an int
    #species = models.ForeignKey('System', models.DO_NOTHING, db_column='species')
    # species is not foreign key anymore, but char
    species = models.CharField(max_length=60, blank=True, null=True)
    subspecies = models.CharField(max_length=50, blank=True, null=True)
    locality = models.CharField(max_length=150, blank=True, null=True)
    administrative_area = models.CharField(max_length=150, blank=True, null=True)
    country = models.CharField(max_length=10, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    scenic_area = models.CharField(max_length=150, blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, blank=True, null=True)
    habitat = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    age = models.CharField(max_length=10, blank=True, null=True)
    specimen = models.CharField(max_length=150, blank=True, null=True)
    visual_identification = models.PositiveIntegerField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    sound_type = models.CharField(max_length=150, blank=True, null=True)
    background_species = models.CharField(max_length=512, blank=True, null=True)
    sound_quality = models.CharField(max_length=5, blank=True, null=True)
    recording_type = models.CharField(max_length=17, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    weather = models.CharField(max_length=150, blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, blank=True, null=True)
    start_position = models.TimeField(blank=True, null=True)
    end_position = models.TimeField(blank=True, null=True)
    duration = models.TimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, blank=True, null=True)
    filepath = models.CharField(max_length=100, blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, blank=True, null=True)
    sample_rate = models.PositiveIntegerField(blank=True, null=True)
    bit_depth = models.PositiveIntegerField(blank=True, null=True)
    collection = models.CharField(max_length=5, blank=True, null=True)
    unique_identifier = models.CharField(primary_key=True, max_length=100)
    notes = models.TextField(blank=True, null=True)
    usage_permission = models.CharField(max_length=100, blank=True, null=True)
    submission = models.DateTimeField(blank=True, null=True)
    modification = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    sourcefile = models.CharField(db_column='SourceFile', max_length=75, blank=True, null=True)  # Field name made lowercase.
    starttimeinsec = models.FloatField(db_column='StartTimeInSec', blank=True, null=True)  # Field name made lowercase.
    endtimeinsec = models.FloatField(db_column='EndTimeInSec', blank=True, null=True)  # Field name made lowercase.
    durationinsec = models.FloatField(db_column='DurationInSec', blank=True, null=True)  # Field name made lowercase.
    dbid = models.PositiveIntegerField(db_column='DbId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'main'
        verbose_name_plural = "Main"


class System(models.Model):
    class GBIF_choices(models.TextChoices):
        ACCEPTED = 'ACCEPTED'
        SYNONYM = 'SYNONYM'
        CONFLICTING = 'CONFLICTING'
        UNKNOWN = 'UNKNOWN'
        IGNORE = 'IGNORE'
        REVIEWED = 'REVIEWED'

    artname = models.CharField(primary_key=True, db_column='Artname', max_length=60)  # Field name made lowercase.
    synonyme = models.CharField(db_column='Synonyme', max_length=150, blank=True, null=True)  # Field name made lowercase.
    genus = models.CharField(db_column='Genus', max_length=45, blank=True, null=True)  # Field name made lowercase.
    species = models.CharField(db_column='Species', max_length=45, blank=True, null=True)  # Field name made lowercase.
    familia = models.CharField(db_column='Familia', max_length=45, blank=True, null=True)  # Field name made lowercase.
    familie_dt_field = models.CharField(db_column='Familie_dt_', max_length=45, blank=True, null=True)  # Field name made lowercase. Field renamed because it ended with '_'.
    deutscher_name = models.CharField(db_column='Deutscher_Name', max_length=60, blank=True, null=True)  # Field name made lowercase.
    english_name = models.CharField(db_column='English_Name', max_length=60, blank=True, null=True)  # Field name made lowercase.
    author = models.CharField(db_column='Author', max_length=200, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    ordo = models.CharField(db_column='Ordo', max_length=45, blank=True, null=True)  # Field name made lowercase.
    ordnung_dt_field = models.CharField(db_column='Ordnung_dt_', max_length=45, blank=True, null=True)  # Field name made lowercase. Field renamed because it ended with '_'.
    klasse = models.CharField(db_column='Klasse', max_length=45, blank=True, null=True)  # Field name made lowercase.
    #id = models.AutoField(unique=True, primary_key=True)
    #id = models.AutoField(unique=True)
    europa = models.CharField(db_column='Europa', max_length=7, blank=True, null=True)  # Field name made lowercase.
    status_germany = models.CharField(db_column='Status_Germany', max_length=7, blank=True, null=True)  # Field name made lowercase.
    familia_en = models.CharField(db_column='Familia_en', max_length=45, blank=True, null=True)  # Field name made lowercase.
    species_number = models.PositiveIntegerField(db_column='Species_Number', blank=True, null=True)  # Field name made lowercase.
    used_in_main = models.BooleanField(blank=True, null=True)
    gbif_check = models.CharField(db_column='GBIF_check', choices=GBIF_choices.choices, max_length=11, blank=True, null=True)  # Field name made lowercase.
    gbif_usage_key = models.PositiveIntegerField(db_column='GBIF_usage_key', blank=True, null=True)  # Field name made lowercase.
    gbif_response = models.JSONField(db_column='GBIF_response', blank=True, null=True)  # Field name made lowercase.

    def __str__(self):
        return self.artname

    class Meta:
        managed = False
        db_table = 'system'
        verbose_name_plural = "System"

class Laender(models.Model):
    bundesland_land = models.CharField(db_column='Bundesland_Land', primary_key=True, max_length=10, db_collation='latin1_swedish_ci')  # Field name made lowercase.
    bundesland = models.CharField(db_column='Bundesland', max_length=25, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=50, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    iso_two_chars = models.CharField(max_length=2, db_collation='latin1_swedish_ci', blank=True, null=True)

    def __str__(self):
        return self.bundesland

    class Meta:
        managed = False
        db_table = 'laender'
        verbose_name_plural = "Countries"


class Eingabe(models.Model):
    species = models.CharField(max_length=60, blank=True, null=True)
    subspecies = models.CharField(max_length=50, blank=True, null=True)
    locality = models.CharField(max_length=150, blank=True, null=True)
    administrative_area = models.CharField(max_length=150, blank=True, null=True)
    country = models.CharField(max_length=10, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    scenic_area = models.CharField(max_length=150, blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, blank=True, null=True)
    habitat = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    age = models.CharField(max_length=10, blank=True, null=True)
    specimen = models.CharField(max_length=150, blank=True, null=True)
    visual_identification = models.PositiveIntegerField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    sound_type = models.CharField(max_length=150, blank=True, null=True)
    background_species = models.CharField(max_length=512, blank=True, null=True)
    sound_quality = models.CharField(max_length=5, blank=True, null=True)
    recording_type = models.CharField(max_length=17, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    weather = models.CharField(max_length=150, blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, blank=True, null=True)
    start_position = models.TimeField(blank=True, null=True)
    end_position = models.TimeField(blank=True, null=True)
    duration = models.TimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, blank=True, null=True)
    filepath = models.CharField(max_length=100, blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, blank=True, null=True)
    sample_rate = models.PositiveIntegerField(blank=True, null=True)
    bit_depth = models.PositiveIntegerField(blank=True, null=True)
    collection = models.CharField(max_length=5, blank=True, null=True)
    unique_identifier = models.CharField(max_length=100, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    usage_permission = models.CharField(max_length=100, blank=True, null=True)
    submission = models.DateTimeField(blank=True, null=True)
    modification = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)
    sourcefile = models.CharField(db_column='SourceFile', max_length=75, blank=True, null=True)  # Field name made lowercase.
    starttimeinsec = models.FloatField(db_column='StartTimeInSec', blank=True, null=True)  # Field name made lowercase.
    endtimeinsec = models.FloatField(db_column='EndTimeInSec', blank=True, null=True)  # Field name made lowercase.
    durationinsec = models.FloatField(db_column='DurationInSec', blank=True, null=True)  # Field name made lowercase.
    startfrequency = models.FloatField(db_column='StartFrequency', blank=True, null=True)  # Field name made lowercase.
    endfrequency = models.FloatField(db_column='EndFrequency', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'eingabe'
        verbose_name_plural = "Eingabe"


class Shorts(models.Model):
    shorts_id = models.PositiveIntegerField(primary_key=True)
    filename = models.CharField(max_length=150, db_collation='latin1_german1_ci')
    collection = models.CharField(max_length=5, db_collation='latin1_german1_ci')
    category = models.CharField(max_length=10, db_collation='latin1_german1_ci')
    no_wav = models.IntegerField()
    short_mp3 = models.CharField(max_length=150, db_collation='latin1_german1_ci')
    path_to_wav = models.CharField(db_column="wav_short", max_length=260, db_collation='latin1_german1_ci')
    unique_identifier = models.CharField(max_length=150, db_collation='latin1_german1_ci')

    class Meta:
        managed = False
        db_table = 'shorts'
        verbose_name_plural = "Shorts"


class Gbif(models.Model):
    species = models.CharField(max_length=60, db_collation='latin1_german1_ci')
    fullscientificname = models.CharField(db_column='fullScientificName', max_length=322, blank=True, null=True)  # Field name made lowercase.
    subspecies = models.CharField(max_length=50, db_collation='latin1_german1_ci', blank=True, null=True)
    locality = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    administrative_area = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    scenic_area = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    area_name = models.CharField(max_length=315, db_collation='latin1_german1_ci', blank=True, null=True)
    country = models.CharField(max_length=10, db_collation='latin1_german1_ci', blank=True, null=True)
    state = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    latitude = models.FloatField(blank=True, null=True)
    longitude = models.FloatField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, db_collation='latin1_german1_ci', blank=True, null=True)
    habitat = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    sex = models.CharField(max_length=10, db_collation='latin1_german1_ci', blank=True, null=True)
    age = models.CharField(max_length=10, db_collation='latin1_german1_ci', blank=True, null=True)
    specimen = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    visual_identification = models.PositiveIntegerField(blank=True, null=True)
    description = models.TextField(db_collation='latin1_german1_ci', blank=True, null=True)
    sound_type = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    background_species = models.CharField(max_length=512, db_collation='latin1_german1_ci', blank=True, null=True)
    sound_quality = models.CharField(max_length=5, db_collation='latin1_german1_ci', blank=True, null=True)
    recording_type = models.CharField(max_length=18, db_collation='latin1_german1_ci', blank=True, null=True)
    author = models.CharField(max_length=100, db_collation='latin1_german1_ci', blank=True, null=True)
    weather = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, db_collation='latin1_german1_ci', blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, db_collation='latin1_german1_ci', blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, db_collation='latin1_german1_ci', blank=True, null=True)
    start_position = models.TimeField(blank=True, null=True)
    end_position = models.TimeField(blank=True, null=True)
    duration = models.TimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, db_collation='latin1_german1_ci', blank=True, null=True)
    filepath = models.CharField(max_length=100, db_collation='latin1_german1_ci', blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, db_collation='latin1_german1_ci', blank=True, null=True)
    collection = models.CharField(max_length=5, db_collation='latin1_german1_ci', blank=True, null=True)
    unique_identifier = models.CharField(primary_key=True, max_length=255, db_collation='utf8mb3_general_ci')
    notes = models.TextField(db_collation='latin1_german1_ci', blank=True, null=True)
    usage_permission = models.CharField(max_length=100, db_collation='latin1_german1_ci', blank=True, null=True)
    license_uri = models.CharField(max_length=255, db_collation='utf8mb3_general_ci', blank=True, null=True)
    submission = models.DateTimeField(blank=True, null=True)
    modification = models.DateTimeField(blank=True, null=True)
    db_id = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'gbif'
        verbose_name_plural = "GBIF"
