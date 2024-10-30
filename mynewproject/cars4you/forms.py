from django import forms
from . import models

class InputParams(forms.ModelForm):
    class Meta:
        model = models.YourPref
        fields = ['make_weight','engine_weight', 'hp_weight', 'price_weight', 'comfort_weight', 'fun_weight', 'driveability_weight', 'reliability_weight', 'value_weight', 'looks_weight', 'design_weight', 'economics_weight']

