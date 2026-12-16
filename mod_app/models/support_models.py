from django.db import models
from django.db.models.functions import Lower


class TagManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().order_by(Lower("name"))


class Tag(models.Model):
    objects = TagManager()

    class Meta:
        verbose_name = "Topic"
        verbose_name_plural = "Topics"
        ordering = ["name"]

    def __str__(self):
        return self.name

    name = models.CharField(
        max_length=255, unique=True
    )  # this unique constrain is shared between tags and all of its child classes


class Archive(models.Model):
    def __str__(self):
        return self.name

    name = models.CharField(max_length=255, unique=True)


class Location(models.Model):
    def __str__(self):
        return f"{self.name}"

    name = models.CharField(max_length=200)


class GoogleCalendarLink(models.Model):
    link = models.URLField()
