# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django
#     to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models

"""
class Administrators(models.Model):
    standort_id = models.CharField(primary_key=True, max_length=20)
    user_id = models.PositiveIntegerField()

    class Meta:
        managed = False
        db_table = 'administrators'
        unique_together = (('standort_id', 'user_id'),)
"""


class CollectionSessions(models.Model):
    collection_id = models.CharField(max_length=4)
    session_start = models.DateTimeField()
    collection_session = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'collection_sessions'


"""
class FilePermissions(models.Model):
    # Field name made lowercase.
    standortid = models.CharField(db_column='StandortID', max_length=20)
    # Field name made lowercase.
    dateiname = models.CharField(db_column='Dateiname', max_length=75)
    user_id = models.IntegerField()
    grant = models.IntegerField()
    read = models.IntegerField()
    write = models.IntegerField()
    delete = models.IntegerField()
    download = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'file_permissions'
        unique_together = (('standortid', 'dateiname', 'user_id'),)
"""


class GroupFilePermissions(models.Model):
    # Field name made lowercase.
    standortid = models.CharField(db_column='StandortID', max_length=20)
    # Field name made lowercase.
    dateiname = models.CharField(db_column='Dateiname', max_length=75)
    user_id = models.IntegerField()
    grant = models.IntegerField()
    read = models.IntegerField()
    write = models.IntegerField()
    delete = models.IntegerField()
    download = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'group_file_permissions'
        unique_together = (('standortid', 'dateiname', 'user_id'),)


class GroupMembership(models.Model):
    user_id = models.PositiveIntegerField(primary_key=True)
    group_id = models.PositiveIntegerField()

    class Meta:
        managed = False
        db_table = 'group_membership'
        unique_together = (('user_id', 'group_id'),)


class Groups(models.Model):
    group_id = models.AutoField(primary_key=True)
    group_name = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'groups'


class UserFields(models.Model):
    collection = models.CharField(max_length=10)
    user_id = models.PositiveIntegerField()
    field_name = models.CharField(max_length=30)
    table_name = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'user_fields'


"""
class UserLog(models.Model):
    login_name = models.CharField(max_length=100)
    login_date = models.DateTimeField()
    login_ip = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'user_log'
"""
"""
class UserMarkedFiles(models.Model):
    user_id = models.AutoField(primary_key=True)
    unique_identifier = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'user_marked_files'
        unique_together = (('user_id', 'unique_identifier'),)
"""
"""
class UserRestrictions(models.Model):
    user_id = models.IntegerField()
    restriction_type = models.CharField(max_length=100)
    restriction_value = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'user_restrictions'
"""


class Users(models.Model):
    user_lastaction = models.DateTimeField()
    user_id = models.AutoField(primary_key=True)
    user_name = models.CharField(unique=True, max_length=100)
    user_pass = models.CharField(max_length=100)
    user_role = models.ForeignKey(
        'TSARole', models.DO_NOTHING, db_column='user_role', blank=True,
        verbose_name="User role")

    def __str__(self):
        return self.user_name

    class Meta:
        managed = False
        db_table = 'users'
        verbose_name_plural = "Users"


class AuthUser(models.Model):
    id = models.AutoField(primary_key=True)
    password = models.CharField(max_length=128)
    username = models.CharField(unique=True, max_length=150)
    is_superuser = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'auth_user'

"""
class UserPerms(models.Model):
    user_id = models.IntegerField()
    #user = models.ForeignKey(Users, models.DO_NOTHING, db_column='user_id')
    search = models.BooleanField()  # models.IntegerField()
    view_details = models.BooleanField()  # models.IntegerField()
    suggest_data = models.BooleanField()  # models.IntegerField()
    add_data = models.BooleanField()  # models.IntegerField()
    user_administration = models.BooleanField()  # models.IntegerField()
    # connect_database = models.IntegerField()
    internal_material = models.BooleanField()  # models.IntegerField()

    def user_name(self):
        if Users.objects.filter(user_id=self.user_id).exists():
            return Users.objects.get(user_id=self.user_id).user_name
        else:
            return "-"

    def __str__(self):
        return "Permissions for user %s" % self.user_name()
    #    return self.user_id

    class Meta:
        managed = False
        db_table = 'user_permissions'
        verbose_name = "User Permissions"
        verbose_name_plural = "User Permissions"
"""


class TSARole(models.Model):
    role_name = models.CharField(unique=True, max_length=100)
    search = models.BooleanField()
    suggest_data = models.BooleanField()
    internal_material = models.BooleanField()
    edit_data = models.BooleanField()
    unlimited_downloads = models.BooleanField()

    def __str__(self):
        return "%s" % self.role_name

    class Meta:
        managed = False
        db_table = 'tsa_role'
        verbose_name = "Role"
        verbose_name_plural = "Roles"


class UserSessions(models.Model):
    user_id = models.IntegerField()
    session_start = models.DateTimeField()
    user_session = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'user_sessions'


class UserPreferences(models.Model):
    user_id = models.IntegerField()
    basket = models.JSONField()
    result_fields = models.JSONField()
    show_not_downloadable = models.BooleanField()

    def user_name(self):
        if Users.objects.filter(user_id=self.user_id).exists():
            return Users.objects.get(user_id=self.user_id).user_name
        else:
            return "-"

    def __str__(self):
        return "User preferences for user %s" % self.user_name()

    class Meta:
        managed = False
        db_table = 'user_preferences'
        verbose_name = "User Preferences"
        verbose_name_plural = "User Preferences"
