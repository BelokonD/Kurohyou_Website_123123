from django.contrib import admin

from . import models

admin.site.register(models.CharacterType)
admin.site.register(models.Character)
admin.site.register(models.Game)
admin.site.register(models.CharacterRelationship)
admin.site.register(models.GameChapter)
admin.site.register(models.AssociationType)
