from django.shortcuts import render,redirect
from . models import YourPref, Car
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from . import forms
import pandas as pd
from pulp import *
from django.shortcuts import HttpResponse,HttpResponseRedirect
import json
import requests
from bs4 import BeautifulSoup

# Create your views here.



def car_input(request):  # Renamed from prioinput
    field_images = {
        'Silnik': 'https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=600&q=80',
        'Skrzynia Biegów': 'https://images.unsplash.com/photo-1502877338535-766e1452684a?auto=format&fit=crop&w=600&q=80',
        'Napęd': 'https://images.unsplash.com/photo-1465146344425-f00d5f8b7885?auto=format&fit=crop&w=600&q=80',
        'Karoseria': 'https://images.unsplash.com/photo-1503736334956-4c8f8e92946d?auto=format&fit=crop&w=600&q=80',
        'Widoczność': 'https://images.unsplash.com/photo-1461632830798-3adb3034e4c8?auto=format&fit=crop&w=600&q=80',
        'Ergonomia': 'https://images.unsplash.com/photo-1511918984145-48de785d4c4e?auto=format&fit=crop&w=600&q=80',
        'Klimatyzacja': 'https://images.unsplash.com/photo-1519125323398-675f0ddb6308?auto=format&fit=crop&w=600&q=80',
        'Wyciszenie': 'https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=600&q=80',
        'Przestrzeń': 'https://images.unsplash.com/photo-1503736318-4c8f8e92946d?auto=format&fit=crop&w=600&q=80',
        'Koszt utrzymania': 'https://images.unsplash.com/photo-1503736318-4c8f8e92946d?auto=format&fit=crop&w=600&q=80',
        'Jakość/Cena': 'https://images.unsplash.com/photo-1519125323398-675f0ddb6308?auto=format&fit=crop&w=600&q=80',
        'Drobne usterki': 'https://images.unsplash.com/photo-1465101178521-c1a9136a3b99?auto=format&fit=crop&w=600&q=80',
        'Duże userki': 'https://images.unsplash.com/photo-1465101178521-c1a9136a3b99?auto=format&fit=crop&w=600&q=80',
    }
    if request.method == 'POST':
        form = forms.CarPreferencesForm(request.POST, request.FILES)
        if form.is_valid():
            newparams = form.save(commit=False)
            newparams.save()
            engine_weight = form.cleaned_data['engine_weight']
            gearbox_weight = form.cleaned_data['gearbox_weight']
            drivetrain_weight = form.cleaned_data['drivetrain_weight']
            exterior_weight = form.cleaned_data['exterior_weight']
            visibility_weight = form.cleaned_data['visibility_weight']
            ergonomics_weight = form.cleaned_data['ergonomics_weight']
            ac_weight = form.cleaned_data['ac_weight']
            loudness_weight = form.cleaned_data['loudness_weight']
            space_weight = form.cleaned_data['space_weight']
            maint_cost_weight = form.cleaned_data['maint_cost_weight']
            price_quality_weight = form.cleaned_data['price_quality_weight']
            reliability_small_weight = form.cleaned_data['reliability_small_weight']
            reliability_big_weight = form.cleaned_data['reliability_big_weight']
            cars = pd.read_csv('data/CarDB_fixed.csv')  # Updated path
            prio = [
                5,  # ovr_weight default
                engine_weight if engine_weight is not None else 5,
                gearbox_weight if gearbox_weight is not None else 5,
                drivetrain_weight if drivetrain_weight is not None else 5,
                exterior_weight if exterior_weight is not None else 5,
                visibility_weight if visibility_weight is not None else 5,
                ergonomics_weight if ergonomics_weight is not None else 5,
                ac_weight if ac_weight is not None else 5,
                loudness_weight if loudness_weight is not None else 5,
                space_weight if space_weight is not None else 5,
                maint_cost_weight if maint_cost_weight is not None else 5,
                price_quality_weight if price_quality_weight is not None else 5,
                reliability_small_weight if reliability_small_weight is not None else 5,
                reliability_big_weight if reliability_big_weight is not None else 5
            ]
            carsnorm = cars.copy()
            for col in carsnorm.columns[2:16]:
                carsnorm[col] = (carsnorm[col] - carsnorm[col].min()) / (carsnorm[col].max() - carsnorm[col].min()) * 100
            for idx, col in enumerate(carsnorm.columns[2:16]):  
                carsnorm[col] = carsnorm[col] * prio[idx] #this code should multiply each column by a corresponding value in prio list

        # for column in carsnorm.columns: 
	    #     carsnorm[column]=(carsnorm[column]-carsnorm[column].min())/(carsnorm[column].max()-carsnorm[column].min())
        #carsnorm=(carsnorm-carsnorm.min())/(carsnorm.max()-carsnorm.min())
        # for i in carsnorm.columns:
        #     carsnorm[i]=carsnorm[i]*prio[list(carsnorm.columns).index(i)]
        
            carsnorm['mean'] = [carsnorm.iloc[i, 2:16].sum() / sum(prio) for i in carsnorm.index] # this code should apply to columns 2 to 16
            carsnorm['mean'] = (carsnorm['mean'] - carsnorm['mean'].min()) / (carsnorm['mean'].max() - carsnorm['mean'].min()) * 100 # normalize to 0-100 range
            for col in carsnorm.columns[2:16]:
                carsnorm[col] = (carsnorm[col] - carsnorm[col].min()) / (carsnorm[col].max() - carsnorm[col].min()) * 100
            carsnorm['mean']=carsnorm['mean'].round(decimals=1)
        #carsnorm['mean'] = (carsnorm['mean'] - carsnorm['mean'].min()) / (carsnorm['mean'].max() - carsnorm['mean'].min())	
        #carsnorm.iloc[:, 2:] = carsnorm.iloc[:, 2:].round(decimals=2) # this code should apply to all columns starting from index 2
            carsnorm.columns.values[0:16] = ['make','model','ovr_weight', 'engine_weight', 'gearbox_weight', 'drivetrain_weight', 'exterior_weight', 'visibility_weight', 'ergonomics_weight', 'ac_weight', 'loudness_weight', 'space_weight', 'maint_cost_weight', 'price_quality_weight', 'reliability_small_weight', 'reliability_big_weight']
            carsnorm = carsnorm[carsnorm.apply(lambda row: (row == 5.0).sum() / len(row) < 0.8, axis=1)]
            cols=carsnorm.columns.to_list()
            cols = cols[-1:] + cols[:-1]
            carsnorm = carsnorm[cols]

        #carsnorm['model'] = carsnorm['model'].apply(lambda x: ' '.join(map(str, x)) if isinstance(x, list) else str(x))
        #carsnorm['model'] = carsnorm['model'].apply(lambda x: ' '.join(eval(x)) if isinstance(x, str) else str(x))
        # def fetch_car_price(make, model):
        #     model_limited = ' '.join(model.split()[:4])  # Limit model to maximum 4 words/elements
        #     query = f"{make} {model_limited} cena"
        #     url = f"https://www.google.com/search?q={query}"
        #     headers = {
        #     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"}
        #     response = requests.get(url, headers=headers)
        #     soup = BeautifulSoup(response.text, 'html.parser')
        #     price = None
        #     for div in soup.find_all("div"):
        #         if "$" in div.text:
        #             price = div.text
        #             break
        #     return price

        #carsnorm = carsnorm.head(20)  # Limit to first 3 rows for testing

        #carsnorm['price'] = carsnorm.apply(lambda row: fetch_car_price(row['make'], row['model']), axis=1)
        #carsnorm.sort_values(by=['mean'],ascending=1)
        # print(carsnorm.sort_values(by=['mean'],ascending=0))
            geeks_object = carsnorm.sort_values(by=['mean'],ascending=0).to_html()
        # return HttpResponse(geeks_object)
            json_records = carsnorm.sort_values(by=['mean'], ascending=0).to_json(orient='records')
            json_records = carsnorm.sort_values(by=['mean'],ascending=0).to_json(orient ='records') 

            data = [] 
            data = json.loads(json_records)
            context = {'d': data}
            request.session['context']=context
            return HttpResponseRedirect('results/')  # Updated URL
    else:
        form = forms.CarPreferencesForm()
    return render(request, 'cars/car_input.html', {'form': form, 'field_images': field_images})

def car_results(request):  # Renamed from resultlist
    context = request.session['context']
    return render(request, 'cars/car_results.html', context)



