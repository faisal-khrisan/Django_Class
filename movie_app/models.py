from django.db import models

# Create your models here.
class Movie(models.Model):
    title = models.CharField(max_length=50, null=False)
    D_O_P = models.IntegerField()
    description = models.TextField()
    active = models.BooleanField(default=True, null=False)

    def __str__(self):
        return self.title