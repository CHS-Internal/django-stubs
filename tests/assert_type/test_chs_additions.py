"""What the CHS-Internal fork declares and django-stubs does not. One file, so upstream merges never touch it."""

from __future__ import annotations

from typing import assert_type

from django.conf import settings
from django.contrib.auth.models import Group, PermissionsMixin
from django.core.cache.backends.db import DatabaseCache
from django.db import models
from django.db.models.fields.related_descriptors import ManyRelatedManager
from django.http import HttpResponse

assert_type(settings.AUTH_USER_MODEL, str)


class Owned(models.Model):
    # Each of these reported the `null: bool` overload as deprecated while the setting was `Any`.
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    holder = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")

    class Meta:
        app_label = "auth"


def reverse_accessor(group: Group, user: PermissionsMixin) -> None:
    assert_type(group.user_set, ManyRelatedManager[PermissionsMixin, models.Model])
    group.user_set.add(user)


def private_attributes(cache: DatabaseCache, response: HttpResponse) -> None:
    assert_type(cache._table, str)
    response._csp_config = {"form-action": ["'self'"]}
    response._csp_ro_config = {}
