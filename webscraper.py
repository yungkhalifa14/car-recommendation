from bs4 import BeautifulSoup
import requests
import csv
import re
from time import sleep
from tqdm import tqdm
import pandas as pd


# #marki
# URL='https://www.autocentrum.pl/oceny/'
# page = requests.get(URL)
# soup = BeautifulSoup(page.content, "html.parser")
# link_list_1 = []
# for container in soup.findAll('div', class_='make-wrapper popular-make'):
#     link_list_1.append(container.find('a', href=True,class_="make")['href'])

# # print('link_list_1')
# # print(link_list_1)
# #modele
# link_list_car_model =[]

# for link in link_list_1:
#     URL='https://www.autocentrum.pl'+link
#     page = requests.get(URL)
#     soup = BeautifulSoup(page.content, "html.parser")
#     #modele
#     for container in soup.findAll('a', class_='car-selector-box photo-loader big-box'):
#         link_list_car_model.append(container['href'])


# # print ('link_list_car_model')
# # print (link_list_car_model)

# # print(URL+link_list_car_model[0])

# # generacje
# link_2= link_list_car_model[0]
# # print (URL+link_2)
# linki_plik = open('linki.txt','w')
# for link in link_list_car_model:
#     try:
#         URL='https://www.autocentrum.pl'+link
#         print(URL)
#         page = requests.get(URL)
#         soup = BeautifulSoup(page.content, "html.parser")
#         for container in soup.findAll('a', class_='car-selector-box'):
#             link_list_car_model.append(container['href'])
#             linki_plik.write("%s\n" % container['href'])
#             print(container['href'])
    
#     except:
#         print ('error')



csv_file = open('CarDB.csv', 'w')
csv_writer = csv.writer(csv_file)
column_names=['make', 'model', 'rating', 'price']
rating_columns=[]
for i in range(14):
    rating_column_name= 'Rating ' + str(i)
    rating_columns.append(rating_column_name)
column_names= column_names[:2] + rating_columns + column_names[3:]
#print(rating_columns)
#column_names=['Make', 'Model', 'Rating', 'Price']
#csv_writer.writerow(['Make', 'Model', 'Rating', 'Price'])
csv_writer.writerow(column_names)
csv_linki= open('linki.txt','r')
data_linki = csv_linki.read()
data_linki_list=data_linki.replace('\n', ' ').split(' ')
#print(data_linki_list[5])
for link in data_linki_list: #dany model
    try:
        URL='https://www.autocentrum.pl'+link
        page = requests.get(URL)
        soup = BeautifulSoup(page.content, "html.parser")
        #print(URL)
    except:
        print('URL error')
    # Szukanie ocen
    # for container in soup.findAll('div', class_='rate-summary-wrapper active'):
    container=soup.find('div', class_='rate-summary-wrapper')
    if container:
        try:
            Model = container.find('div',class_='top-filter-box-wrapper').find('h1',class_='primary-header bold').find('span').text.split()[1:]
            Make = container.find('div',class_='top-filter-box-wrapper').find('h1',class_='primary-header bold').find('span').text.split()[0]
                # csv_writer.writerow([name])
            # print(Model)
            # print(Make)
        except:
            print('error1')
        try: # głowny rating
            if container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box positive'):
                Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box positive').find('div', class_='value').text
                Rating = re.findall('\d+\,\d+',Rating)[0]
                Rating = Rating.replace(',','.')
                Rating = float(Rating)
                #print(Rating)
            else:
                try:
                    Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box negative').find('div', class_='value').text
                    Rating = re.findall('\d+\,\d+',Rating)[0]
                    Rating = Rating.replace(',','.')
                    Rating = float(Rating)
                    #print('else works')
                except:
                    #print('doesnt work')
                    Rating = 0.0
            
        except:
            print('error')
            #print (Rating)
        rating_list=[] #pozostałe ratingi
        container_1=soup.findAll('div',class_='row')[2].find('div',class_='col-md-6')
        #print(container_1)
        if container_1.findAll('div',class_='rating-wrapper'):
            for container in container_1.findAll('div',class_='rating-wrapper'):
                for container in container.findAll('div',class_='rate-box-container'):
                    rating_value = container.text
                    rating_value = re.findall('\d+\,\d+',rating_value)[0]
                    rating_value = rating_value.replace(',','.')
                    rating_value = float(rating_value)
                    #print(rating_value)
                    
                    rating_list.append(rating_value)
                
        else:
            print('cant find rating wrapper')
        try:
            link = '/'.join(link.split('/')[:-2]).replace('/oceny', '') + '/'
            URL = 'https://www.autocentrum.pl/nowe' + link
            page = requests.get(URL)
            soup = BeautifulSoup(page.content, "html.parser")
            print(URL)
            #URL = 'https://www.autocentrum.pl/nowe' + link
        except:
            print('URL error')
        price_container = soup.find('span', class_='number')
        if price_container:
            price_container = price_container.text.strip().replace(' ', '')
            price_container = ''.join(filter(str.isdigit, price_container))
            if len(price_container) > 6:
                price_container = price_container[:6] + '-' + price_container[6:]
        else:
            price_container = '0'
        
        print(price_container)
        #price_container = soup.find_all('div', class_='price')
        # if price_container:
        #     price = price_container.text.strip()
        # else:
        #     price = 'N/A'
        #print(price_container)
        price=price_container
        # price_container = soup.find_all('div', class_='price')
        # print(price_container)
        # for container in price_container:
        #     if price_container:
        #         price_span = container.find('span', class_='number')
        #         if price_span:
        #             price = price_span.text
        #         else:
        #             price = 'N/A'
        #     else:
        #         price = 'N/A'

        rtg_dict = {}
        for i in range(len(rating_list)):
            rtg_dict["Rating {}".format(i)] = rating_list[i]
        row = [Make, Model] + [rtg_dict.get(column, 0) for column in rating_columns] + [price]
        csv_writer.writerow(row)
        #print(rtg_dict)
        # csv_writer.writerow([Make, Model,Rating ,rating_list, Price])
    else:
        print('no container')
    
    #print([Make, Model,Rating ,Rating_list, Price])
    # Update column names



# Replace the first row with new_column_names
# csv_file.seek(0)
# csv_writer.writerow(new_column_names)
# csv_file.truncate()

    # Load the CSV file into a DataFrame
csv_file.close()
# Load the CSV file into a DataFrame
df = pd.read_csv('CarDB.csv')

# Convert the 'model' column from list of strings to a single string
df['model'] = df['model'].apply(lambda x: ' '.join(eval(x)) if isinstance(x, str) else x)
new_column_names = ['make', 'model', 'ovr_weight', 'engine_weight', 'gearbox_weight', 'drivetrain_weight', 'exterior_weight', 'visibility_weight', 'ergonomics_weight', 'ac_weight', 'loudness_weight', 'space_weight', 'maint_cost_weight', 'price_quality_weight', 'reliability_small_weight', 'reliability_big_weight', 'price']

df.columns = new_column_names
# Save the updated DataFrame back to the CSV file
df.to_csv('CarDB.csv', index=False)



