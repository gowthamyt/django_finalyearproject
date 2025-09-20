from django.db import models
from django.contrib.auth.models import User
from django.utils.timezone import now

# Create your models here.
class Source(models.Model):
    name = models.CharField(max_length=255, verbose_name="Income Category")

    def __str__(self):
        return self.name

class Category(models.Model):
    name = models.CharField(max_length=255, verbose_name="Expense Category")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'

class Expense(models.Model):
    amount = models.FloatField()
    date = models.DateField(default=now, verbose_name="Expense Amount")
    description = models.TextField(verbose_name="Description")
    owner = models.ForeignKey(to=User, on_delete=models.CASCADE, verbose_name="Owner")
    category = models.ForeignKey(to=Category, on_delete=models.DO_NOTHING, verbose_name="Expense Category")

    # ✅ NEW LINE: Add source to Expense
    source = models.ForeignKey(to=Source, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="Income Source")

    def __str__(self):
        return self.description

    class Meta:
        ordering = ['-date']  # Fixed from ordering: to ordering =
