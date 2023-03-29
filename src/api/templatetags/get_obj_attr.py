# -*- coding: utf-8 -*-
from django import template

register = template.Library()


@register.filter
def get_obj_attr(obj, attr):
    attr = getattr(obj, attr, '')
    if not attr:
        attr = ''
    return attr
