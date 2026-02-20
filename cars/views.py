from django.shortcuts import render,redirect
from . import forms
import pandas as pd
from pulp import *
from django.shortcuts import HttpResponseRedirect, render, redirect
import json
from .car_data_processing import get_car_details_dict
from collections import defaultdict
import csv
from django.core.paginator import Paginator

# Create your views here.



def car_input(request):  # Renamed from prioinput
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

            # geeks_object = carsnorm.sort_values(by=['mean'],ascending=0).to_html()
            data = json.loads(json_records)
            context = {'d': data}
            request.session['context']=context
            return HttpResponseRedirect('results/')  # Updated URL
    else:
        form = forms.CarPreferencesForm()
    return render(request, 'cars/car_input.html', {'form': form})

def normalize_key(make, model):
    """
    Normalize make and model strings for consistent dictionary key usage.
    """
    return (str(make).strip().lower(), str(model).strip().lower())

def car_results(request):  # Renamed from resultlist
    """
    View to display car results based on user preferences.

    Parameters:
        request (HttpRequest): The HTTP request object containing session data.

    Returns:
        HttpResponse: Renders the 'cars/car_results.html' template with car data context,
                      or redirects to 'car_input' if context is missing.
    """
    context = request.session.get('context')
    if context is None:
        return redirect('car_input')  # or render an error page if preferred
    car_details_dict = get_car_details_dict()
    # Normalize keys in car_details_dict
    norm_car_details_dict = {normalize_key(k[0], k[1]): v for k, v in car_details_dict.items()}
    # Load photo matches (allow multiple images per car)
    photo_matches = defaultdict(list)
    with open("data/car_photo_matches.csv", newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = (row['make'].strip().lower(), row['model'].strip().lower())
            photo_matches[key].append(row['filename'])

    for car in context['d']:
        key = normalize_key(car['make'], car['model'])
        details = norm_car_details_dict.get(key, {})
        if not details:
            import logging
            logger = logging.getLogger(__name__)
            logger.debug(f"No details found for: {car['make']} | {car['model']} | key: {key}")
        car['drivetrain_type'] = details.get('drivetrain_type', '-')
        car['fuel_type'] = details.get('fuel_type', '-')
        car['fuel_economy'] = details.get('fuel_economy', '-')
        car['body_type'] = details.get('body_type', '-')
        car['year'] = details.get('year', '-')
        car['description'] = details.get('description', '-')
        # Set photo_urls from match file if available
        if key in photo_matches:
            car['photo_urls'] = [f"car_photos/{fname}" for fname in photo_matches[key]]
        else:
            car['photo_urls'] = []
        car['photo_url'] = car['photo_urls'][0] if car['photo_urls'] else ''

    # PAGINATION LOGIC
    d = context['d']
    page_number = request.GET.get('page', 1)
    paginator = Paginator(d, 10)  # 10 results per page
    page_obj = paginator.get_page(page_number)

    return render(request, 'cars/car_results.html', {
        'page_obj': page_obj,
        'paginator': paginator,
        'd': page_obj.object_list,  # for compatibility if needed
    })