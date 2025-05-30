from django.db import models
from django.core.validators import MinValueValidator,MaxValueValidator

# Create your models here.

class YourPref(models.Model):
    ovr_weight= models.FloatField(default='5')
    engine_weight= models.FloatField(default='5')
    gearbox_weight= models.FloatField(default='5')
    drivetrain_weight= models.FloatField(default='5')
    exterior_weight= models.FloatField(default='5')
    visibility_weight= models.FloatField(default='5')
    ergonomics_weight= models.FloatField(default='5')
    ac_weight= models.FloatField(default='5')
    loudness_weight= models.FloatField(default='5')
    space_weight= models.FloatField(default='5')
    maint_cost_weight= models.FloatField(default='5')
    price_quality_weight= models.FloatField(default='5')
    reliability_small_weight= models.FloatField(default='5')
    reliability_big_weight= models.FloatField(default='5')
    
class Car(models.Model):
    make=models.TextField()
    model=models.TextField()
    ovr= models.FloatField(default='5')
    engine= models.FloatField(default='5')
    gearbox= models.FloatField(default='5')
    drivetrain= models.FloatField(default='5')
    exterior= models.FloatField(default='5')
    visibility= models.FloatField(default='5')
    ergonomics= models.FloatField(default='5')
    ac= models.FloatField(default='5')
    loudness= models.FloatField(default='5')
    space= models.FloatField(default='5')
    maint_cost= models.FloatField(default='5')
    price_quality= models.FloatField(default='5')
    reliability_small= models.FloatField(default='5')
    reliability_big= models.FloatField(default='5')