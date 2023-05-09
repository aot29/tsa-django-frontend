# -*- coding: utf-8 -*-
from django.contrib import admin

from .user_models import Users, UserPerms
from search_api.models import Main, System, Laender, Eingabe, Gbif
from django_server_access_logs.models import AccessLogsModel
from django.contrib.auth.models import Group, User


class MultiDBModelAdmin(admin.ModelAdmin):
    """
    Enable registering models in multiple databases.
    """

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


# remove the admin user settings (for clarity)
admin.site.unregister(Group)
admin.site.unregister(User)

#########################################################
# reguister UI components for each model


@admin.register(AccessLogsModel)
class AccessLogsAdmin(TSAStatsDatabaseAdmin):
    actions = None
    readonly_fields = (
        "session_key", "path", "method", "data", "ip_address", "referrer", "timestamp"
    )

    def has_add_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False


@admin.register(Users)
class UserAdmin(TSAUserDatabaseAdmin):
    list_display = ("user_id", "user_name")
    order = ["-user_id"]
    readonly_fields = ["user_id"]
    list_display_links = list_display


@admin.register(UserPerms)
class UserPermAdmin(TSAUserDatabaseAdmin):
    list_display = (
        "user_id", "user_name", "search", "view_details", "suggest_data",
        "add_data", "internal_material"  # "user_administration",
    )
    order = ["-user_id"]
    readonly_fields = ["user_id"]
    list_display_links = list_display


@admin.register(Main)
class MainAdmin(TSADataDatabaseAdmin):
    list_display = (
        "species", "recording_date", "collection",
        "filename", "unique_identifier"
    )
    list_filter = ("collection", "tape_identifier")
    ordering = ["-recording_date", "-collection"]
    list_display_links = list_display


@admin.register(System)
class SystemAdmin(TSADataDatabaseAdmin):
    list_display = ("artname", "deutscher_name", "english_name", "familia", "ordo", "klasse")
    list_filter = ["klasse"]
    ordering = ["artname"]
    list_display_links = list_display


@admin.register(Laender)
class LaenderAdmin(TSADataDatabaseAdmin):
    list_display = ("bundesland", "country")
    ordering = ["bundesland"]
    list_display_links = list_display


@admin.register(Eingabe)
class EingabeAdmin(TSADataDatabaseAdmin):
    list_display = (
        "user_id", "submission",
        "filename", "unique_identifier"
    )
    list_filter = ("user_id", "collection", "tape_identifier")
    ordering = ["-submission"]
    list_display_links = list_display


@admin.register(Gbif)
class GBIFAdmin(TSADataDatabaseAdmin):
    list_display = (
        "species", "recording_date", "collection",
        "filename", "unique_identifier"
    )
    list_filter = ("collection", "tape_identifier")
    ordering = ["species"]
    list_display_links = list_display
