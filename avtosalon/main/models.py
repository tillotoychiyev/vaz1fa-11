from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=155)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk} Name: {self.name}"


class Car(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    year = models.PositiveIntegerField(default=0)
    color = models.CharField(max_length=255, default='white')
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    category = models.ForeignKey(Brand, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk} Name: {self.name}"