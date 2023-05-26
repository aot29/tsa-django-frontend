# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Annotations(models.Model):
    filename = models.CharField(max_length=75)
    description = models.TextField(blank=True, null=True)
    start_time = models.FloatField(blank=True, null=True)
    end_time = models.FloatField(blank=True, null=True)
    annotator = models.CharField(max_length=3, blank=True, null=True)
    software = models.CharField(max_length=45, blank=True, null=True)
    type = models.CharField(max_length=5, blank=True, null=True)
    created = models.DateTimeField(blank=True, null=True)
    collection = models.CharField(max_length=4)

    class Meta:
        managed = False
        db_table = 'annotations'


class Aufnahme(models.Model):
    kurzform = models.CharField(db_column='Kurzform', primary_key=True, max_length=1)  # Field name made lowercase.
    beschreibung = models.CharField(db_column='Beschreibung', max_length=30, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'aufnahme'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Autoren(models.Model):
    kurz = models.CharField(db_column='Kurz', primary_key=True, max_length=3, db_collation='latin1_swedish_ci')  # Field name made lowercase.
    name = models.CharField(db_column='Name', max_length=35, db_collation='latin1_swedish_ci')  # Field name made lowercase.
    institution = models.CharField(db_column='Institution', max_length=90, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'autoren'


class Copyright(models.Model):
    id = models.CharField(db_column='ID', primary_key=True, max_length=20)  # Field name made lowercase.
    beschreibung = models.CharField(db_column='Beschreibung', max_length=100)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'copyright'


class DataLinks(models.Model):
    unique_identifier = models.CharField(primary_key=True, max_length=100)  # The composite primary key (unique_identifier, id) found, that is not supported. The first column is selected.
    id = models.PositiveIntegerField()

    class Meta:
        managed = False
        db_table = 'data_links'
        unique_together = (('unique_identifier', 'id'),)


class DistinctAge(models.Model):
    ageid = models.CharField(db_column='AgeId', primary_key=True, max_length=45)  # Field name made lowercase.
    ageen = models.CharField(db_column='AgeEn', unique=True, max_length=45)  # Field name made lowercase.
    agedt = models.CharField(db_column='AgeDt', unique=True, max_length=45)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'distinct_age'


class DistinctClass(models.Model):
    classid = models.CharField(db_column='ClassId', primary_key=True, max_length=45)  # Field name made lowercase.
    classen = models.CharField(db_column='ClassEn', unique=True, max_length=45, blank=True, null=True)  # Field name made lowercase.
    classdt = models.CharField(db_column='ClassDt', max_length=45, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'distinct_class'


class DistinctSex(models.Model):
    sexid = models.CharField(db_column='SexId', primary_key=True, max_length=45)  # Field name made lowercase.
    sexen = models.CharField(db_column='SexEn', unique=True, max_length=45)  # Field name made lowercase.
    sexdt = models.CharField(db_column='SexDt', max_length=45, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'distinct_sex'


class DistinctSoundQuality(models.Model):
    soundqualityid = models.CharField(db_column='SoundQualityId', primary_key=True, max_length=5)  # Field name made lowercase.
    soundqualityen = models.CharField(db_column='SoundQualityEn', unique=True, max_length=45)  # Field name made lowercase.
    soundqualitydt = models.CharField(db_column='SoundQualityDt', unique=True, max_length=45)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'distinct_sound_quality'


class DistinctSoundType(models.Model):
    soundtypeid = models.CharField(db_column='SoundTypeId', primary_key=True, max_length=128)  # Field name made lowercase.
    soundtypeen = models.CharField(db_column='SoundTypeEn', max_length=128, blank=True, null=True)  # Field name made lowercase.
    soundtypedt = models.CharField(db_column='SoundTypeDt', max_length=128, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'distinct_sound_type'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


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


class ErrorMessages(models.Model):
    error_id = models.CharField(primary_key=True, max_length=100)
    deutsch = models.CharField(max_length=100, blank=True, null=True)
    english = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'error_messages'


class Feldnamen(models.Model):
    tabelle = models.CharField(db_column='Tabelle', primary_key=True, max_length=152)  # Field name made lowercase. The composite primary key (Tabelle, Feldname) found, that is not supported. The first column is selected.
    feldname = models.CharField(db_column='Feldname', max_length=100)  # Field name made lowercase.
    deutsch = models.CharField(max_length=100)
    english = models.CharField(max_length=100)
    espanol = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'feldnamen'
        unique_together = (('tabelle', 'feldname'),)


class FormatTest(models.Model):
    time = models.TimeField()
    date = models.DateField()
    datetime = models.DateTimeField()
    key = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'format_test'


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


class IndexData(models.Model):
    id = models.PositiveIntegerField()
    frequency_band = models.FloatField()
    time = models.FloatField()
    feature_class = models.PositiveIntegerField()

    class Meta:
        managed = False
        db_table = 'index_data'


class IndexFilenames(models.Model):
    filename = models.CharField(max_length=100)
    collection = models.CharField(max_length=10)

    class Meta:
        managed = False
        db_table = 'index_filenames'


class IndexResults(models.Model):
    query_id = models.CharField(max_length=40)
    filename = models.CharField(max_length=40)
    collection = models.CharField(max_length=10)
    time = models.FloatField()
    ranking = models.FloatField()

    class Meta:
        managed = False
        db_table = 'index_results'


class Iso3166(models.Model):
    two_chars = models.CharField(max_length=2, blank=True, null=True)
    three_chars = models.CharField(max_length=3, blank=True, null=True)
    number = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    deutsch = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'iso3166'


class Labels(models.Model):
    label_id = models.CharField(primary_key=True, max_length=100)
    deutsch = models.CharField(max_length=200, blank=True, null=True)
    english = models.CharField(max_length=200, blank=True, null=True)
    espanol = models.CharField(max_length=200, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'labels'


class Laender(models.Model):
    bundesland_land = models.CharField(db_column='Bundesland_Land', primary_key=True, max_length=10, db_collation='latin1_swedish_ci')  # Field name made lowercase.
    bundesland = models.CharField(db_column='Bundesland', max_length=25, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=50, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    iso_two_chars = models.CharField(max_length=2, db_collation='latin1_swedish_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'laender'


class LinkedData(models.Model):
    unique_identifier = models.CharField(max_length=100)
    description = models.CharField(max_length=255, blank=True, null=True)
    link = models.CharField(max_length=2555, blank=True, null=True)
    data_type = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'linked_data'


class Main(models.Model):
    species = models.ForeignKey('System', models.DO_NOTHING, db_column='species')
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
    dbid = models.PositiveIntegerField(db_column='DbId', unique=True, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'main'


class MainDescription(models.Model):
    unique_identifier = models.CharField(primary_key=True, max_length=100, db_collation='latin1_swedish_ci')
    description = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    description_en = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_description'


class MainHistory(models.Model):
    action = models.CharField(max_length=8, blank=True, null=True)
    revision = models.AutoField(primary_key=True)  # The composite primary key (revision, unique_identifier) found, that is not supported. The first column is selected.
    action_datetime = models.DateTimeField()
    species = models.CharField(max_length=60)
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
    recording_type = models.CharField(max_length=22, blank=True, null=True)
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
    unique_identifier = models.CharField(max_length=100)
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
    dbid = models.PositiveIntegerField(db_column='DbId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'main_history'
        unique_together = (('revision', 'unique_identifier'),)


class MainOld(models.Model):
    species = models.CharField(max_length=60)
    subspecies = models.CharField(max_length=50, blank=True, null=True)
    locality = models.CharField(max_length=150, blank=True, null=True)
    administrative_area = models.CharField(max_length=150, blank=True, null=True)
    country = models.CharField(max_length=10, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    scenic_area = models.CharField(max_length=150, blank=True, null=True)
    latitude_deg = models.IntegerField(blank=True, null=True)
    latitude_min = models.IntegerField(blank=True, null=True)
    latitude_sec = models.IntegerField(blank=True, null=True)
    longitude_deg = models.IntegerField(blank=True, null=True)
    longitude_min = models.IntegerField(blank=True, null=True)
    longitude_sec = models.IntegerField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, blank=True, null=True)
    habitat = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    age = models.CharField(max_length=10, blank=True, null=True)
    specimen = models.CharField(max_length=150, blank=True, null=True)
    visual_identification = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    sound_type = models.CharField(max_length=150, blank=True, null=True)
    background_sounds = models.CharField(max_length=255, blank=True, null=True)
    sound_quality = models.CharField(max_length=5, blank=True, null=True)
    recording_type = models.CharField(max_length=18, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    weather = models.CharField(max_length=150, blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, blank=True, null=True)
    start_position = models.DateTimeField(blank=True, null=True)
    end_position = models.DateTimeField(blank=True, null=True)
    duration = models.DateTimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, blank=True, null=True)
    filepath = models.CharField(max_length=100, blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, blank=True, null=True)
    collection = models.CharField(max_length=4, blank=True, null=True)
    unique_identifier = models.CharField(primary_key=True, max_length=100)
    notes = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    usage_permission = models.CharField(max_length=100, blank=True, null=True)
    submission_date = models.DateField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'main_old'


class Metadatacollection(models.Model):
    source_id = models.AutoField(primary_key=True)
    source_code = models.CharField(max_length=250, blank=True, null=True)
    source_name = models.CharField(max_length=250, blank=True, null=True)
    source_update = models.DateTimeField(blank=True, null=True)
    source_version = models.CharField(max_length=250, blank=True, null=True)
    source_url = models.CharField(max_length=250, blank=True, null=True)
    source_expiry = models.DateTimeField(blank=True, null=True)
    source_number_of_records = models.IntegerField(blank=True, null=True)
    dataset_title = models.CharField(max_length=255, blank=True, null=True)
    dataset_citationtext = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'metadatacollection'


class Metadatadb(models.Model):
    db_id = models.AutoField(primary_key=True)
    source_id_fk = models.IntegerField(blank=True, null=True)
    supplier_supplied_when = models.DateTimeField(blank=True, null=True)
    supplier_organisation = models.CharField(max_length=250, blank=True, null=True)
    supplier_organisation_code = models.CharField(max_length=50, blank=True, null=True)
    supplier_person = models.CharField(max_length=250, blank=True, null=True)
    supplier_url = models.CharField(max_length=250, blank=True, null=True)
    supplier_adress = models.CharField(max_length=250, blank=True, null=True)
    supplier_telephone = models.CharField(max_length=50, blank=True, null=True)
    supplier_email = models.CharField(max_length=250, blank=True, null=True)
    legal_owner_organisation = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_organisation_code = models.CharField(max_length=50, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_person = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_adress = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_telephone = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_email = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    legal_owner_url = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    terms_of_use = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    acknowledgement = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    description = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    disclaimer = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    restrictions = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    logo_url = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    statement_url = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)
    copyright = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    ipr = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    rights_url = models.CharField(max_length=250, db_collation='latin1_swedish_ci', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'metadatadb'


class Recordists(models.Model):
    recordist = models.CharField(db_column='Recordist', primary_key=True, max_length=55, db_collation='latin1_german1_ci')  # Field name made lowercase.
    institution = models.CharField(db_column='Institution', max_length=90, db_collation='latin1_german1_ci', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'recordists'


class RefClasses(models.Model):
    refclassname = models.CharField(db_column='RefClassName', primary_key=True, max_length=100)  # Field name made lowercase.
    refclassid = models.CharField(db_column='RefClassId', max_length=100, blank=True, null=True)  # Field name made lowercase.
    state = models.PositiveIntegerField(db_column='State')  # Field name made lowercase.
    patterns = models.PositiveIntegerField(db_column='Patterns')  # Field name made lowercase.
    songs = models.PositiveIntegerField(db_column='Songs', blank=True, null=True)  # Field name made lowercase.
    calls = models.PositiveIntegerField(db_column='Calls', blank=True, null=True)  # Field name made lowercase.
    instrumentals = models.PositiveIntegerField(db_column='Instrumentals', blank=True, null=True)  # Field name made lowercase.
    juveniles = models.PositiveIntegerField(db_column='Juveniles', blank=True, null=True)  # Field name made lowercase.
    undefined = models.PositiveIntegerField(db_column='Undefined', blank=True, null=True)  # Field name made lowercase.
    art_dt = models.CharField(db_column='Art_dt', max_length=100, blank=True, null=True)  # Field name made lowercase.
    art_dt_imagesearch = models.CharField(db_column='Art_dt_ImageSearch', max_length=100, blank=True, null=True)  # Field name made lowercase.
    datefirstcreated = models.DateTimeField(db_column='DateFirstCreated', blank=True, null=True)  # Field name made lowercase.
    datelastmodified = models.DateTimeField(db_column='DateLastModified', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ref_classes'


class RefPatterns(models.Model):
    refpatternid = models.CharField(db_column='RefPatternId', primary_key=True, max_length=11)  # Field name made lowercase.
    refclassname = models.CharField(db_column='RefClassName', max_length=100)  # Field name made lowercase.
    state = models.PositiveIntegerField(db_column='State')  # Field name made lowercase.
    duration = models.FloatField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    type = models.CharField(db_column='Type', max_length=9, blank=True, null=True)  # Field name made lowercase.
    quality = models.CharField(db_column='Quality', max_length=7, blank=True, null=True)  # Field name made lowercase.
    ranking = models.PositiveIntegerField(db_column='Ranking', blank=True, null=True)  # Field name made lowercase.
    editedbyexpert = models.PositiveIntegerField(db_column='EditedByExpert', blank=True, null=True)  # Field name made lowercase.
    calltype = models.CharField(db_column='CallType', max_length=100, blank=True, null=True)  # Field name made lowercase.
    comments = models.TextField(db_column='Comments', blank=True, null=True)  # Field name made lowercase.
    refpatternname = models.CharField(db_column='RefPatternName', unique=True, max_length=100)  # Field name made lowercase.
    srcfileid = models.CharField(db_column='SrcFileId', max_length=100)  # Field name made lowercase.
    srcfilename = models.CharField(db_column='SrcFileName', max_length=100)  # Field name made lowercase.
    srcfilestartposition = models.PositiveIntegerField(db_column='SrcFileStartPosition', blank=True, null=True)  # Field name made lowercase.
    srcfileendposition = models.PositiveIntegerField(db_column='SrcFileEndPosition', blank=True, null=True)  # Field name made lowercase.
    srcfilesamplerate = models.PositiveIntegerField(db_column='SrcFileSampleRate', blank=True, null=True)  # Field name made lowercase.
    srcfilebitdepth = models.PositiveIntegerField(db_column='SrcFileBitDepth', blank=True, null=True)  # Field name made lowercase.
    gain = models.FloatField(db_column='Gain', blank=True, null=True)  # Field name made lowercase.
    recut = models.PositiveIntegerField(db_column='ReCut', blank=True, null=True)  # Field name made lowercase.
    datefirstcreated = models.DateTimeField(db_column='DateFirstCreated', blank=True, null=True)  # Field name made lowercase.
    datelastmodified = models.DateTimeField(db_column='DateLastModified', blank=True, null=True)  # Field name made lowercase.
    userid = models.PositiveIntegerField(db_column='UserId', blank=True, null=True)  # Field name made lowercase.
    srcfilelocality = models.CharField(db_column='SrcFileLocality', max_length=150, blank=True, null=True)  # Field name made lowercase.
    srcfilelatitude = models.FloatField(db_column='SrcFileLatitude', blank=True, null=True)  # Field name made lowercase.
    srcfilelongitude = models.FloatField(db_column='SrcFileLongitude', blank=True, null=True)  # Field name made lowercase.
    refclassid = models.CharField(db_column='RefClassId', max_length=7, blank=True, null=True)  # Field name made lowercase.
    subclassid = models.CharField(db_column='SubClassId', max_length=8, blank=True, null=True)  # Field name made lowercase.
    soundclassid = models.CharField(db_column='SoundClassId', max_length=9, blank=True, null=True)  # Field name made lowercase.
    individualid = models.PositiveIntegerField(db_column='IndividualId', blank=True, null=True)  # Field name made lowercase.
    freqmin = models.PositiveIntegerField(db_column='FreqMin', blank=True, null=True)  # Field name made lowercase.
    freqmax = models.PositiveIntegerField(db_column='FreqMax', blank=True, null=True)  # Field name made lowercase.
    openaccess = models.PositiveIntegerField(db_column='OpenAccess', blank=True, null=True)  # Field name made lowercase.
    patternrecognitionset = models.PositiveIntegerField(db_column='PatternRecognitionSet', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', unique=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ref_patterns'


class RefWebtraffic(models.Model):
    id = models.AutoField(db_column='Id', unique=True)  # Field name made lowercase.
    timestamp = models.DateTimeField(db_column='TimeStamp', blank=True, null=True)  # Field name made lowercase.
    ip = models.CharField(db_column='Ip', max_length=45, blank=True, null=True)  # Field name made lowercase.
    useragent = models.CharField(db_column='UserAgent', max_length=256, blank=True, null=True)  # Field name made lowercase.
    netipuserip = models.CharField(db_column='NetIpUserIp', max_length=45, blank=True, null=True)  # Field name made lowercase.
    netipcountrycode = models.CharField(db_column='NetIpCountryCode', max_length=45, blank=True, null=True)  # Field name made lowercase.
    netipcountry = models.CharField(db_column='NetIpCountry', max_length=100, blank=True, null=True)  # Field name made lowercase.
    netipstate = models.CharField(db_column='NetIpState', max_length=100, blank=True, null=True)  # Field name made lowercase.
    netipcity = models.CharField(db_column='NetIpCity', max_length=100, blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'ref_webtraffic'


class RestFranke(models.Model):
    species = models.CharField(max_length=60)
    subspecies = models.CharField(max_length=50, blank=True, null=True)
    locality = models.CharField(max_length=150, blank=True, null=True)
    administrative_area = models.CharField(max_length=150, blank=True, null=True)
    country = models.CharField(max_length=10, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    scenic_area = models.CharField(max_length=150, blank=True, null=True)
    latitude_deg = models.IntegerField(blank=True, null=True)
    latitude_min = models.IntegerField(blank=True, null=True)
    latitude_sec = models.IntegerField(blank=True, null=True)
    longitude_deg = models.IntegerField(blank=True, null=True)
    longitude_min = models.IntegerField(blank=True, null=True)
    longitude_sec = models.IntegerField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, blank=True, null=True)
    habitat = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    age = models.CharField(max_length=10, blank=True, null=True)
    specimen = models.CharField(max_length=150, blank=True, null=True)
    visual_identification = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    sound_type = models.CharField(max_length=150, blank=True, null=True)
    background_sounds = models.CharField(max_length=255, blank=True, null=True)
    sound_quality = models.CharField(max_length=5, blank=True, null=True)
    recording_type = models.CharField(max_length=15, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    weather = models.CharField(max_length=150, blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, blank=True, null=True)
    start_position = models.DateTimeField(blank=True, null=True)
    end_position = models.DateTimeField(blank=True, null=True)
    duration = models.DateTimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, blank=True, null=True)
    filepath = models.CharField(max_length=100, blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, blank=True, null=True)
    collection = models.CharField(max_length=4, blank=True, null=True)
    unique_identifier = models.CharField(primary_key=True, max_length=100)
    notes = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    usage_permission = models.CharField(max_length=100, blank=True, null=True)
    submission_date = models.DateField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'rest_franke'


class SimilaritySearchBardeli(models.Model):
    filename = models.CharField(primary_key=True, max_length=75)
    format = models.CharField(max_length=45, blank=True, null=True)
    filename_alt = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'similarity_search_bardeli'


class SoundTypes(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)  # Field name made lowercase.
    soundtypeen = models.CharField(db_column='SoundTypeEn', unique=True, max_length=255)  # Field name made lowercase.
    soundtypedt = models.CharField(db_column='SoundTypeDt', unique=True, max_length=255)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'sound_types'


class Standort(models.Model):
    name = models.CharField(db_column='Name', max_length=100, blank=True, null=True)  # Field name made lowercase.
    url = models.CharField(db_column='URL', max_length=200, blank=True, null=True)  # Field name made lowercase.
    id = models.CharField(db_column='ID', primary_key=True, max_length=20)  # Field name made lowercase.
    password = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'standort'


class StandortProperties(models.Model):
    id = models.CharField(db_column='ID', max_length=3)  # Field name made lowercase.
    property = models.CharField(max_length=45)
    value = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'standort_properties'


class System(models.Model):
    artname = models.CharField(db_column='Artname', primary_key=True, max_length=60)  # Field name made lowercase.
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
    id = models.AutoField(unique=True)
    europa = models.CharField(db_column='Europa', max_length=7, blank=True, null=True)  # Field name made lowercase.
    status_germany = models.CharField(db_column='Status_Germany', max_length=7, blank=True, null=True)  # Field name made lowercase.
    familia_en = models.CharField(db_column='Familia_en', max_length=45, blank=True, null=True)  # Field name made lowercase.
    species_number = models.PositiveIntegerField(db_column='Species_Number', blank=True, null=True)  # Field name made lowercase.
    used_in_main = models.IntegerField(blank=True, null=True)
    gbif_check = models.CharField(db_column='GBIF_check', max_length=11, blank=True, null=True)  # Field name made lowercase.
    gbif_usage_key = models.PositiveIntegerField(db_column='GBIF_usage_key', blank=True, null=True)  # Field name made lowercase.
    gbif_response = models.JSONField(db_column='GBIF_response', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'system'


class SystemIoc32(models.Model):
    species = models.CharField(db_column='Species', primary_key=True, max_length=60)  # Field name made lowercase.
    ordo = models.CharField(db_column='Ordo', max_length=20, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    familia = models.CharField(db_column='Familia', max_length=20, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    species_en = models.CharField(db_column='Species_en', max_length=60, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    familia_en = models.CharField(db_column='Familia_en', max_length=45, blank=True, null=True)  # Field name made lowercase.
    species_dt = models.CharField(db_column='Species_dt', max_length=60, blank=True, null=True)  # Field name made lowercase.
    lfd_nr_ext = models.PositiveIntegerField(db_column='Lfd_Nr_ext', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'system_ioc_3_2'


class Test(models.Model):
    species = models.ForeignKey(System, models.DO_NOTHING, db_column='species')
    subspecies = models.CharField(max_length=50, blank=True, null=True)
    locality = models.CharField(max_length=150, blank=True, null=True)
    administrative_area = models.CharField(max_length=150, blank=True, null=True)
    country = models.CharField(max_length=10, blank=True, null=True)
    state = models.CharField(max_length=150, blank=True, null=True)
    scenic_area = models.CharField(max_length=150, blank=True, null=True)
    latitude_deg = models.IntegerField(blank=True, null=True)
    latitude_min = models.IntegerField(blank=True, null=True)
    latitude_sec = models.IntegerField(blank=True, null=True)
    longitude_deg = models.IntegerField(blank=True, null=True)
    longitude_min = models.IntegerField(blank=True, null=True)
    longitude_sec = models.IntegerField(blank=True, null=True)
    altitude = models.IntegerField(blank=True, null=True)
    recording_date = models.DateField(blank=True, null=True)
    recording_time = models.CharField(max_length=10, blank=True, null=True)
    habitat = models.CharField(max_length=150, blank=True, null=True)
    sex = models.CharField(max_length=10, blank=True, null=True)
    age = models.CharField(max_length=10, blank=True, null=True)
    specimen = models.CharField(max_length=150, blank=True, null=True)
    visual_identification = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    sound_type = models.CharField(max_length=150, blank=True, null=True)
    background_sounds = models.CharField(max_length=255, blank=True, null=True)
    sound_quality = models.CharField(max_length=1, blank=True, null=True)
    recording_type = models.CharField(max_length=13, blank=True, null=True)
    author = models.CharField(max_length=100, blank=True, null=True)
    weather = models.CharField(max_length=150, blank=True, null=True)
    recording_equipment = models.CharField(max_length=150, blank=True, null=True)
    tape_speed = models.IntegerField(blank=True, null=True)
    tape_identifier = models.CharField(max_length=25, blank=True, null=True)
    tape_number = models.IntegerField(blank=True, null=True)
    recording_number = models.IntegerField(blank=True, null=True)
    track = models.CharField(max_length=2, blank=True, null=True)
    start_position = models.DateTimeField(blank=True, null=True)
    end_position = models.DateTimeField(blank=True, null=True)
    duration = models.DateTimeField(blank=True, null=True)
    filename = models.CharField(max_length=75, blank=True, null=True)
    filepath = models.CharField(max_length=100, blank=True, null=True)
    alternate_filename = models.CharField(max_length=75, blank=True, null=True)
    collection = models.CharField(max_length=4, blank=True, null=True)
    unique_identifier = models.CharField(primary_key=True, max_length=100)
    notes = models.TextField(db_collation='latin1_swedish_ci', blank=True, null=True)
    usage_permission = models.CharField(max_length=100, blank=True, null=True)
    submission_date = models.DateTimeField(blank=True, null=True)
    user_id = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'test'


class Testeingabe(models.Model):
    species = models.CharField(db_column='Species', primary_key=True, max_length=60)  # Field name made lowercase.
    subspecies = models.CharField(max_length=45, blank=True, null=True)
    locality = models.CharField(max_length=45, blank=True, null=True)
    administrative_area = models.CharField(max_length=45, blank=True, null=True)
    country = models.CharField(max_length=45, blank=True, null=True)
    state = models.CharField(max_length=45, blank=True, null=True)
    scenic_area = models.CharField(max_length=45, blank=True, null=True)
    longitude_de = models.CharField(max_length=45, blank=True, null=True)
    longitude_min = models.CharField(max_length=45, blank=True, null=True)
    longitude_sec = models.CharField(max_length=45, blank=True, null=True)
    latitude_deg = models.CharField(max_length=45, blank=True, null=True)
    latitude_min = models.CharField(max_length=45, blank=True, null=True)
    latitude_sec = models.CharField(max_length=45, blank=True, null=True)
    altitude = models.CharField(max_length=45, blank=True, null=True)
    recording_date = models.CharField(max_length=45, blank=True, null=True)
    recording_timel = models.CharField(max_length=45, blank=True, null=True)
    habitat = models.CharField(max_length=45, blank=True, null=True)
    sex = models.CharField(max_length=45, blank=True, null=True)
    age = models.CharField(max_length=45, blank=True, null=True)
    specimen = models.CharField(max_length=45, blank=True, null=True)
    visual_identification = models.CharField(max_length=45, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    sound_type = models.CharField(max_length=45, blank=True, null=True)
    background_sounds = models.CharField(max_length=45, blank=True, null=True)
    sound_quality = models.CharField(max_length=45, blank=True, null=True)
    recording_type = models.CharField(max_length=45, blank=True, null=True)
    author = models.CharField(max_length=45, blank=True, null=True)
    weather = models.CharField(max_length=45, blank=True, null=True)
    recording_equipment = models.CharField(max_length=45, blank=True, null=True)
    tape_speed = models.CharField(max_length=45, blank=True, null=True)
    tape_identifyer = models.CharField(max_length=45, blank=True, null=True)
    tape_number = models.CharField(max_length=45, blank=True, null=True)
    recording_number = models.CharField(max_length=45, blank=True, null=True)
    track = models.CharField(max_length=45, blank=True, null=True)
    start_position = models.CharField(max_length=45, blank=True, null=True)
    end_position = models.CharField(max_length=45, blank=True, null=True)
    duration = models.CharField(max_length=45, blank=True, null=True)
    filename = models.CharField(max_length=45, blank=True, null=True)
    filepath = models.CharField(max_length=45, blank=True, null=True)
    alternate_filename = models.CharField(max_length=45, blank=True, null=True)
    collection = models.CharField(max_length=45, blank=True, null=True)
    unique_identifier = models.CharField(max_length=45, blank=True, null=True)
    notes = models.CharField(max_length=45, blank=True, null=True)
    usage_permission = models.CharField(max_length=45, blank=True, null=True)
    submission_date = models.CharField(max_length=45, blank=True, null=True)
    user_id = models.CharField(max_length=45, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'testeingabe'


class TextLabels(models.Model):
    label_id = models.CharField(primary_key=True, max_length=100)
    deutsch = models.TextField(blank=True, null=True)
    english = models.TextField(blank=True, null=True)
    espanol = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'text_labels'


class Train(models.Model):
    classname = models.CharField(db_column='ClassName', max_length=45, db_collation='latin1_german1_ci', blank=True, null=True)  # Field name made lowercase.
    xenocantoid = models.PositiveIntegerField(db_column='XenoCantoId', unique=True, blank=True, null=True)  # Field name made lowercase.
    soundtype = models.CharField(db_column='SoundType', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    quality = models.IntegerField(db_column='Quality', blank=True, null=True)  # Field name made lowercase.
    duration = models.FloatField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    locality = models.TextField(db_column='Locality', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)  # Field name made lowercase.
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)  # Field name made lowercase.
    elevation = models.IntegerField(db_column='Elevation', blank=True, null=True)  # Field name made lowercase.
    recordist = models.TextField(db_column='Recordist', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    time = models.TimeField(db_column='Time', blank=True, null=True)  # Field name made lowercase.
    genus = models.CharField(db_column='Genus', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    species = models.CharField(db_column='Species', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    subspecies = models.CharField(db_column='SubSpecies', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    englishname = models.CharField(db_column='EnglishName', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    originalfilename = models.TextField(db_column='OriginalFileName', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    license = models.CharField(db_column='License', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    birdseen = models.PositiveIntegerField(db_column='BirdSeen', blank=True, null=True)  # Field name made lowercase.
    playbackused = models.PositiveIntegerField(db_column='PlaybackUsed', blank=True, null=True)  # Field name made lowercase.
    samplerate = models.PositiveIntegerField(db_column='SampleRate', blank=True, null=True)  # Field name made lowercase.
    bitrate = models.PositiveIntegerField(db_column='BitRate', blank=True, null=True)  # Field name made lowercase.
    channels = models.PositiveIntegerField(db_column='Channels', blank=True, null=True)  # Field name made lowercase.
    backgroundspecies = models.CharField(db_column='BackgroundSpecies', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField(db_column='Created', blank=True, null=True)  # Field name made lowercase.
    modified = models.DateTimeField(db_column='Modified', blank=True, null=True)  # Field name made lowercase.
    europe = models.PositiveIntegerField(db_column='Europe', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'train'


class TrainEuropeV01(models.Model):
    classid = models.CharField(db_column='ClassId', max_length=45, blank=True, null=True)  # Field name made lowercase.
    classname = models.CharField(db_column='ClassName', max_length=45, db_collation='latin1_german1_ci')  # Field name made lowercase.
    filename = models.CharField(db_column='FileName', unique=True, max_length=255, db_collation='utf8mb3_general_ci')  # Field name made lowercase.
    collection = models.CharField(db_column='Collection', max_length=128, blank=True, null=True)  # Field name made lowercase.
    soundtype = models.CharField(db_column='SoundType', max_length=511, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    duration = models.FloatField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    recordist = models.TextField(db_column='Recordist', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=128, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    locality = models.TextField(db_column='Locality', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)  # Field name made lowercase.
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)  # Field name made lowercase.
    elevation = models.FloatField(db_column='Elevation', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    time = models.TimeField(db_column='Time', blank=True, null=True)  # Field name made lowercase.
    quality = models.CharField(db_column='Quality', max_length=45, blank=True, null=True)  # Field name made lowercase.
    backgroundspecies = models.CharField(db_column='BackgroundSpecies', max_length=1024, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    srcfilename = models.CharField(db_column='SrcFileName', max_length=255, db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField(db_column='Created', blank=True, null=True)  # Field name made lowercase.
    modified = models.DateTimeField(db_column='Modified', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'train_europe_v01'


class WebnewMain(models.Model):
    species = models.CharField(max_length=60)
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
    recording_type = models.CharField(max_length=18, blank=True, null=True)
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
    startfrequency = models.FloatField(db_column='StartFrequency', blank=True, null=True)  # Field name made lowercase.
    endfrequency = models.FloatField(db_column='EndFrequency', blank=True, null=True)  # Field name made lowercase.
    dbid = models.PositiveIntegerField(db_column='DbId', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'webnew_main'


class WebnewSystemShorts(models.Model):
    specieslt = models.IntegerField(db_column='SpeciesLt')  # Field name made lowercase.
    speciesde = models.IntegerField(db_column='SpeciesDe')  # Field name made lowercase.
    speciesen = models.IntegerField(db_column='SpeciesEn')  # Field name made lowercase.
    familialt = models.IntegerField(db_column='FamiliaLt')  # Field name made lowercase.
    familiade = models.IntegerField(db_column='FamiliaDe')  # Field name made lowercase.
    familiaen = models.IntegerField(db_column='FamiliaEn')  # Field name made lowercase.
    ordolt = models.IntegerField(db_column='OrdoLt')  # Field name made lowercase.
    ordode = models.IntegerField(db_column='OrdoDe')  # Field name made lowercase.
    ordoen = models.IntegerField(db_column='OrdoEn')  # Field name made lowercase.
    classlt = models.IntegerField(db_column='ClassLt')  # Field name made lowercase.
    classde = models.IntegerField(db_column='ClassDe')  # Field name made lowercase.
    classen = models.IntegerField(db_column='ClassEn')  # Field name made lowercase.
    author = models.IntegerField(db_column='Author')  # Field name made lowercase.
    speciesid = models.IntegerField(db_column='SpeciesId')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'webnew_system_shorts'


class WebnewSystemShortsLtReplacement(models.Model):
    specieslt = models.IntegerField(db_column='SpeciesLt')  # Field name made lowercase.
    speciesde = models.IntegerField(db_column='SpeciesDe')  # Field name made lowercase.
    speciesen = models.IntegerField(db_column='SpeciesEn')  # Field name made lowercase.
    familialt = models.IntegerField(db_column='FamiliaLt')  # Field name made lowercase.
    familiade = models.IntegerField(db_column='FamiliaDe')  # Field name made lowercase.
    familiaen = models.IntegerField(db_column='FamiliaEn')  # Field name made lowercase.
    ordolt = models.IntegerField(db_column='OrdoLt')  # Field name made lowercase.
    ordode = models.IntegerField(db_column='OrdoDe')  # Field name made lowercase.
    ordoen = models.IntegerField(db_column='OrdoEn')  # Field name made lowercase.
    classlt = models.IntegerField(db_column='ClassLt')  # Field name made lowercase.
    classde = models.IntegerField(db_column='ClassDe')  # Field name made lowercase.
    classen = models.IntegerField(db_column='ClassEn')  # Field name made lowercase.
    author = models.IntegerField(db_column='Author')  # Field name made lowercase.
    speciesid = models.IntegerField(db_column='SpeciesId')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'webnew_system_shorts_lt_replacement'


class XenoCanto(models.Model):
    classname = models.CharField(db_column='ClassName', max_length=45, db_collation='latin1_german1_ci', blank=True, null=True)  # Field name made lowercase.
    xenocantoid = models.PositiveIntegerField(db_column='XenoCantoId', unique=True, blank=True, null=True)  # Field name made lowercase.
    soundtype = models.CharField(db_column='SoundType', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    quality = models.IntegerField(db_column='Quality', blank=True, null=True)  # Field name made lowercase.
    duration = models.FloatField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    locality = models.TextField(db_column='Locality', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)  # Field name made lowercase.
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)  # Field name made lowercase.
    elevation = models.FloatField(db_column='Elevation', blank=True, null=True)  # Field name made lowercase.
    recordist = models.TextField(db_column='Recordist', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    time = models.TimeField(db_column='Time', blank=True, null=True)  # Field name made lowercase.
    genus = models.CharField(db_column='Genus', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    species = models.CharField(db_column='Species', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    subspecies = models.CharField(db_column='SubSpecies', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    englishname = models.CharField(db_column='EnglishName', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    originalfilename = models.TextField(db_column='OriginalFileName', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    license = models.CharField(db_column='License', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    birdseen = models.PositiveIntegerField(db_column='BirdSeen', blank=True, null=True)  # Field name made lowercase.
    playbackused = models.PositiveIntegerField(db_column='PlaybackUsed', blank=True, null=True)  # Field name made lowercase.
    samplerate = models.PositiveIntegerField(db_column='SampleRate', blank=True, null=True)  # Field name made lowercase.
    bitrate = models.PositiveIntegerField(db_column='BitRate', blank=True, null=True)  # Field name made lowercase.
    channels = models.PositiveIntegerField(db_column='Channels', blank=True, null=True)  # Field name made lowercase.
    filesize = models.PositiveIntegerField(db_column='FileSize', blank=True, null=True)  # Field name made lowercase.
    backgroundspecies = models.CharField(db_column='BackgroundSpecies', max_length=1024, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField(db_column='Created', blank=True, null=True)  # Field name made lowercase.
    modified = models.DateTimeField(db_column='Modified', blank=True, null=True)  # Field name made lowercase.
    webstate = models.PositiveIntegerField(db_column='WebState', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'xeno_canto'


class XenoCantoBackup2016(models.Model):
    classname = models.CharField(db_column='ClassName', max_length=45, db_collation='latin1_german1_ci', blank=True, null=True)  # Field name made lowercase.
    xenocantoid = models.PositiveIntegerField(db_column='XenoCantoId', unique=True, blank=True, null=True)  # Field name made lowercase.
    soundtype = models.CharField(db_column='SoundType', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    quality = models.IntegerField(db_column='Quality', blank=True, null=True)  # Field name made lowercase.
    duration = models.FloatField(db_column='Duration', blank=True, null=True)  # Field name made lowercase.
    country = models.CharField(db_column='Country', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    locality = models.TextField(db_column='Locality', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)  # Field name made lowercase.
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)  # Field name made lowercase.
    elevation = models.IntegerField(db_column='Elevation', blank=True, null=True)  # Field name made lowercase.
    recordist = models.TextField(db_column='Recordist', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    date = models.DateField(db_column='Date', blank=True, null=True)  # Field name made lowercase.
    time = models.TimeField(db_column='Time', blank=True, null=True)  # Field name made lowercase.
    genus = models.CharField(db_column='Genus', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    species = models.CharField(db_column='Species', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    subspecies = models.CharField(db_column='SubSpecies', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    englishname = models.CharField(db_column='EnglishName', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    originalfilename = models.TextField(db_column='OriginalFileName', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    license = models.CharField(db_column='License', max_length=45, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    birdseen = models.PositiveIntegerField(db_column='BirdSeen', blank=True, null=True)  # Field name made lowercase.
    playbackused = models.PositiveIntegerField(db_column='PlaybackUsed', blank=True, null=True)  # Field name made lowercase.
    samplerate = models.PositiveIntegerField(db_column='SampleRate', blank=True, null=True)  # Field name made lowercase.
    bitrate = models.PositiveIntegerField(db_column='BitRate', blank=True, null=True)  # Field name made lowercase.
    channels = models.PositiveIntegerField(db_column='Channels', blank=True, null=True)  # Field name made lowercase.
    backgroundspecies = models.CharField(db_column='BackgroundSpecies', max_length=255, db_collation='latin1_swedish_ci', blank=True, null=True)  # Field name made lowercase.
    remarks = models.TextField(db_column='Remarks', db_collation='utf8mb3_general_ci', blank=True, null=True)  # Field name made lowercase.
    created = models.DateTimeField(db_column='Created', blank=True, null=True)  # Field name made lowercase.
    modified = models.DateTimeField(db_column='Modified', blank=True, null=True)  # Field name made lowercase.
    europe = models.PositiveIntegerField(db_column='Europe', blank=True, null=True)  # Field name made lowercase.
    dbid = models.AutoField(db_column='DbId', primary_key=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'xeno_canto_backup2016'
