# -*- coding: utf-8 -*-
from django.contrib import admin
from .user_models import Users, UserPreferences, TSARole
from search_api.models import Main, System, Laender, Eingabe, Shorts
from django_server_access_logs.models import AccessLogsModel
from django.contrib.auth.models import User, Group
from django import forms
from django.forms import widgets
from django.db.models import JSONField
import json
# import logging
import hashlib


class PrettyJSONWidget(widgets.Textarea):
    """
    Custom JSON widget
    https://stackoverflow.com/questions/48145992/showing-json-field-in-django-admin
    """

    def format_value(self, value):
        try:
            value = json.dumps(json.loads(value), indent=2, sort_keys=True)
            # these lines will try to adjust size of TextArea to fit to content
            row_lengths = [len(r) for r in value.split('\n')]
            self.attrs['rows'] = min(max(len(row_lengths) + 2, 10), 30)
            self.attrs['cols'] = min(max(max(row_lengths) + 2, 40), 120)
            return value
        except Exception:
            return super(PrettyJSONWidget, self).format_value(value)


class MultiDBModelAdmin(admin.ModelAdmin):
    """
    Enable registering models in multiple databases.
    """

    # Pretty-print JSON using custom widget defined above
    formfield_overrides = {
        JSONField: {'widget': PrettyJSONWidget}
    }

    def save_model(self, request, obj, form, change):
        # Tell Django to save objects to the 'other' database.
        obj.save(using=self.using)

    def delete_model(self, request, obj):
        # Tell Django to delete objects from the 'other' database
        obj.delete(using=self.using)

    def get_queryset(self, request):
        # Tell Django to look for objects on the 'other' database.
        return super().get_queryset(request).using(self.using)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        # Tell Django to populate ForeignKey widgets using a query
        # on the 'other' database.
        return super().formfield_for_foreignkey(db_field, request, using=self.using, **kwargs)

    def formfield_for_manytomany(self, db_field, request, **kwargs):
        # Tell Django to populate ManyToMany widgets using a query
        # on the 'other' database.
        return super().formfield_for_manytomany(db_field, request, using=self.using, **kwargs)

    class Media:
        """Append the stylesheet from /src/api/collect/css/"""
        css = {
            "all": ("css/admin.css",)
        }


class TSAUserDatabaseAdmin(MultiDBModelAdmin):
    """
    class variable "using" should be the name of the database
    as in settings.py (i.e. not as in mysql)
    """
    using = 'user'


class TSADataDatabaseAdmin(MultiDBModelAdmin):
    """
    class variable "using" should be the name of the database
    as in settings.py (i.e. not as in mysql)
    """
    using = 'data'


class TSAStatsDatabaseAdmin(MultiDBModelAdmin):
    """
    class variable "using" should be the name of the database
    as in settings.py (i.e. not as in mysql)
    """
    using = 'stats'


admin.site.site_header = "TSA Admin"
# remove the admin user settings (for clarity)
admin.site.unregister(Group)
admin.site.unregister(User)

#########################################################
# reguister UI components for each model


@admin.register(AccessLogsModel)
class AccessLogsAdmin(TSAStatsDatabaseAdmin):
    """Access logs, can't be edited"""

    actions = None
    readonly_fields = (
        "session_key", "path", "method", "data", "referrer", "timestamp"
    )

    def has_add_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False


class UserAdminForm(forms.ModelForm):
    """
    * Add a field new password
    """
    new_password = forms.CharField(widget=forms.PasswordInput, required=False)

    class Meta:
        model = Users
        fields = "__all__"


@admin.register(Users)
class UserAdmin(TSAUserDatabaseAdmin):
    list_display = ("user_id", "user_name", "user_role")
    order = ["-user_id"]
    readonly_fields = ["user_id"]
    list_display_links = list_display
    form = UserAdminForm
    exclude = ["user_pass"]  # Hide password field

    def save_model(self, request, obj, form, change):
        """
        If field new_password has a value:
        * Encode plain text password as md5 hash
        * Replace old password with new (in user obj)
        """
        new_password = request.POST['new_password'].strip()
        if new_password:
            new_password = new_password.encode('utf-8')
            encoded_new_password = hashlib.md5(new_password).hexdigest()
            obj.user_pass = encoded_new_password
        super().save_model(request, obj, form, change)


"""
@admin.register(UserPerms)
class UserPermAdmin(TSAUserDatabaseAdmin):
    list_display = (
        "user_name", "search", "view_details", "suggest_data",
        "add_data", "internal_material"  # "user_administration",
    )
    order = ["-user_name"]
    list_display_links = list_display
"""

@admin.register(TSARole)
class GroupAdmin(TSAUserDatabaseAdmin):
    list_display = (
        "role_name", "search", "suggest_data",
        "internal_material", "edit_data", "unlimited_downloads"
    )
    order = ["role_name"]
    list_display_links = list_display


@admin.register(UserPreferences)
class UserPreferencesAdmin(TSAUserDatabaseAdmin):
    pass


@admin.register(Main)
class MainAdmin(TSADataDatabaseAdmin):
    list_display = (
        "species", "recording_date", "collection",
        "filename", "unique_identifier"
    )
    list_filter = ("collection", "tape_identifier", "species")
    ordering = ["-recording_date", "-collection"]
    list_display_links = list_display


@admin.register(System)
class SystemAdmin(TSADataDatabaseAdmin):
    list_display = ("artname", "deutscher_name", "used_in_main", "gbif_check")
    list_filter = ["used_in_main", "gbif_check"]
    ordering = ["artname"]
    list_display_links = list_display
    # don't put gbif_response in read-only, as the custom widget will not work
    readonly_fields = ["used_in_main", "gbif_usage_key"]


@admin.register(Laender)
class LaenderAdmin(TSADataDatabaseAdmin):
    list_display = ("bundesland", "country")
    ordering = ["bundesland"]
    list_display_links = list_display


@admin.register(Eingabe)
class EingabeAdmin(TSADataDatabaseAdmin):
    list_display = (
        "user_id",
        "filename", "unique_identifier", "submission", "modification"
    )
    list_filter = ("user_id", "collection", "tape_identifier")
    ordering = ["-modification"]
    list_display_links = list_display


@admin.register(Shorts)
class ShortsAdmin(TSADataDatabaseAdmin):
    list_display = (
        "filename", "collection"
    )
    ordering = ["filename"]
    list_display_links = list_display
