from django.db import models

class Ogrenci(models.Model):

    ad = models.CharField(max_length=100)
    soyad = models.CharField(max_length=100)
    yas = models.IntegerField()

    def __str__(self):
        return self.ad