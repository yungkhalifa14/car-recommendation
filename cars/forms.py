from django import forms
from . import models

class CarPreferencesForm(forms.ModelForm):  # Renamed from InputParams
    class Meta:
        model = models.YourPref
        # fields = ['make_weight','engine_weight', 'hp_weight', 'price_weight', 'comfort_weight', 'fun_weight', 'driveability_weight', 'reliability_weight', 'value_weight', 'looks_weight', 'design_weight', 'economics_weight']
        fields = ['ovr_weight','engine_weight','gearbox_weight','drivetrain_weight','exterior_weight','visibility_weight','ergonomics_weight','ac_weight','loudness_weight','space_weight','maint_cost_weight','price_quality_weight', 'reliability_small_weight', 'reliability_big_weight']
        labels = {'ovr_weight':'Ocena Ogólna',
                  'engine_weight':'Silnik',
                  'gearbox_weight':'Skrzynia Biegów',
                  'drivetrain_weight':'Napęd',
                  'exterior_weight':'Karoseria',
                  'visibility_weight':'Widoczność',
                  'ergonomics_weight':'Ergonomia',
                  'ac_weight':'Klimatyzacja',
                  'loudness_weight':'Wyciszenie',
                  'space_weight':'Przestrzeń',
                  'maint_cost_weight':'Koszt utrzymania',
                  'price_quality_weight':'Jakość/Cena',
                  'reliability_small_weight':'Drobne usterki',
                  'reliability_big_weight':'Duże userki'

        }


