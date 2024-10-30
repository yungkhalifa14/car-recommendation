from django.shortcuts import render,redirect
from . models import YourPref, Car
from django.contrib.auth.decorators import login_required
from . import forms
import pandas as pd
from pulp import *
from django.shortcuts import HttpResponse
import json 
# Create your views here.



def prioinput(request):
    form = forms.InputParams(request.POST, request.FILES)
    if form.is_valid():
        newparams = form.save(commit=False)
        newparams.save()
        make_weight = form.cleaned_data['make_weight']
        engine_weight = form.cleaned_data['engine_weight']
        hp_weight = form.cleaned_data['hp_weight']
        price_weight = form.cleaned_data['price_weight']
        comfort_weight = form.cleaned_data['comfort_weight']
        fun_weight = form.cleaned_data['fun_weight']
        driveability_weight = form.cleaned_data['driveability_weight']
        reliability_weight = form.cleaned_data['reliability_weight']
        value_weight = form.cleaned_data['value_weight']
        looks_weight = form.cleaned_data['looks_weight']
        design_weight = form.cleaned_data['design_weight']
        economics_weight = form.cleaned_data['economics_weight']
        cars = pd.read_csv('./cars4you/cartablecsv.csv')
        prio = [make_weight,engine_weight,hp_weight,price_weight,comfort_weight,fun_weight,driveability_weight,reliability_weight,value_weight,looks_weight,design_weight,economics_weight]
        carsnorm = cars.drop('make',axis=1)

        for i in carsnorm.columns:
            carsnorm[i]=carsnorm[i]*prio[list(carsnorm.columns).index(i)]

        # for column in carsnorm.columns: 
	    #     carsnorm[column]=(carsnorm[column]-carsnorm[column].min())/(carsnorm[column].max()-carsnorm[column].min())
        carsnorm=(carsnorm-carsnorm.min())/(carsnorm.max()-carsnorm.min())
        for i in carsnorm.columns:
            carsnorm[i]=carsnorm[i]*prio[list(carsnorm.columns).index(i)]
        
        carsnorm['mean']=[carsnorm.iloc[i].sum()/sum(prio) for i in carsnorm.index]
        carsnorm['mean'] = (carsnorm['mean'] - carsnorm['mean'].min()) / (carsnorm['mean'].max() - carsnorm['mean'].min())	
        carsnorm['make']=[ cars['make'].iloc[i] for i in cars.index]
        carsnorm=carsnorm.round(decimals=1)
        #carsnorm.sort_values(by=['mean'],ascending=1)
        # print(carsnorm.sort_values(by=['mean'],ascending=0))
        geeks_object = carsnorm.sort_values(by=['mean'],ascending=0).to_html()
        # return HttpResponse(geeks_object)
        json_records = carsnorm.sort_values(by=['mean'],ascending=0).reset_index().to_json(orient ='records') 
        data = [] 
        data = json.loads(json_records) 
        context = {'d': data}
        print (carsnorm)
        return render(request, 'cars4you/resultlist.html', context)
    return render(request, 'cars4you/prioinput.html',{'form':form})

def resultlist(request):
    # list = YourPref.objects.all()
    return render(request, 'cars4you/resultlist.html',{'result':list})


