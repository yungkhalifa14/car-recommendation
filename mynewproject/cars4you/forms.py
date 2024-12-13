from django import forms
from . import models

class InputParams(forms.ModelForm):
    class Meta:
        model = models.YourPref
        # fields = ['make_weight','engine_weight', 'hp_weight', 'price_weight', 'comfort_weight', 'fun_weight', 'driveability_weight', 'reliability_weight', 'value_weight', 'looks_weight', 'design_weight', 'economics_weight']
        fields = ['ovr_weight','engine_weight','gearbox_weight','drivetrain_weight','exterior_weight','visibility_weight','ergonomics_weight','ac_weight','loudness_weight','space_weight','maint_cost_weight','price_quality_weight', 'reliability_small_weight', 'reliability_big_weight']

