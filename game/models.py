from django.db import models

class CharacterType(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class AssociationType(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Character(models.Model):
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to="assets/photo", blank=True, null=True)
    type = models.ForeignKey(CharacterType, on_delete=models.PROTECT)
    def __str__(self):
        return self.name

class Game(models.Model):
    name = models.CharField(max_length=100)
    publishDate = models.DateTimeField()
    genre = models.CharField(max_length=100)
    publisher = models.CharField(max_length=100)
    developer = models.CharField(max_length=100)
    platform = models.CharField(max_length=100)
    countries = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class GameChapter(models.Model):
    game = models.ForeignKey(Game, on_delete=models.PROTECT)
    number = models.IntegerField()
    title = models.CharField(max_length=100)
    def __str__(self):
        return self.title

class CharacterRelationship(models.Model):
    character = models.ForeignKey(Character, on_delete=models.PROTECT)
    game = models.ForeignKey(Game, on_delete=models.PROTECT)
    chapter = models.ForeignKey(GameChapter, on_delete=models.PROTECT)
    description = models.TextField()
    association = models.ForeignKey(AssociationType, on_delete=models.PROTECT)
    def __str__(self):
        return f"{self.character.name} - {self.game.title}"



