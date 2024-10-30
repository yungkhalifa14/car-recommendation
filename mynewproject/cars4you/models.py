from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class YourPref(models.Model):
    make_weight= models.FloatField(default='0')
    engine_weight= models.FloatField(default='0')
    hp_weight= models.FloatField(default='0')
    price_weight= models.FloatField(default='0')
    comfort_weight= models.FloatField(default='0')
    fun_weight= models.FloatField(default='0')
    driveability_weight= models.FloatField(default='0')
    reliability_weight= models.FloatField(default='0')
    value_weight= models.FloatField(default='0')
    looks_weight= models.FloatField(default='0')
    design_weight= models.FloatField(default='0')
    economics_weight= models.FloatField(default='0')
    
class Car(models.Model):
    make = models.FloatField(default='0')
    engine = models.FloatField(default='0')
    hp = models.FloatField(default='0')
    price = models.FloatField(default='0')
    comfort = models.FloatField(default='0')
    fun = models.FloatField(default='0')
    driveability = models.FloatField(default='0')
    reliability = models.FloatField(default='0')
    value = models.FloatField(default='0')
    looks = models.FloatField(default='0')
    design = models.FloatField(default='0')
    economics = models.FloatField(default='0')