# -*- coding: utf-8 -*-
from django import template

register = template.Library()

@register.filter
def split_string(value, arg):
  splits = value.split(arg)
  splits = [split.strip() for split in splits]
  return splits