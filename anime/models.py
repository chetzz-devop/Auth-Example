from django.db import models


class Anime(models.Model):
    name = models.CharField(max_length=400)
    genre = models.CharField(max_length=400)
    main_c = models.CharField(max_length=400)
    ratings = models.CharField(max_length=400)
    img = models.CharField(
        max_length=400, default="https://i.pinimg.com/736x/2c/bc/5e/2cbc5e4cdd1ada819bcad0ac9ada655d.jpg")
