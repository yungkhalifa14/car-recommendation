from bs4 import BeautifulSoup
import requests
import csv
import re
from time import sleep
from tqdm import tqdm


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
csv_writer.writerow(['Make', 'Model', 'Rating', 'Price'])
csv_linki= open('linki.txt','r')
data_linki = csv_linki.read()
data_linki_list=data_linki.replace('\n', ' ').split(' ')
#print(data_linki_list[5])
for link in data_linki_list:
    try:
        URL='https://www.autocentrum.pl'+link
        page = requests.get(URL)
        soup = BeautifulSoup(page.content, "html.parser")
        print(URL)
    except:
        print('URL error')
    for container in soup.findAll('div', class_='rate-summary-wrapper active'):
        Model = container.find('div',class_='top-filter-box-wrapper').find('h1',class_='primary-header bold').find('span').text
        Make = Model.split()[0]
        # csv_writer.writerow([name])
        print(Model)
        print(Make)
        try:
            if container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box positive'):
                Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box positive').find('div', class_='value').text
                Rating = re.findall('\d+\,\d+',Rating)[0]
                Rating = Rating.replace(',','.')
                Rating = float(Rating)
                print('if works')
            else:
                try:
                    Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box negative').find('div', class_='value').text
                    Rating = re.findall('\d+\,\d+',Rating)[0]
                    Rating = Rating.replace(',','.')
                    Rating = float(Rating)
                    print('else works')
                except:
                    print('doesnt work')
                    Rating = 0.0
        
        except:
            print('error')
        print (Rating)
        Price=0
        # try:
        #     Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box positive').find('div', class_='value').text
        #     Rating = re.findall('\d+\,\d+',Rating)[0]
        #     Rating = Rating.replace(',','.')
        #     Rating = float(Rating)
        # except:
        #     Rating = 0.0
        # try:
        #     Rating = container.find('div',class_='summary-boxes-wrapper with-photo').find('div',class_='right-part').find('div',class_='avg-rate info-box negative').find('div', class_='value').text
        #     Rating = re.findall('\d+\,\d+',Rating)[0]
        #     Rating = Rating.replace(',','.')
        #     Rating = float(Rating)
        # except:
        #     Rating = 0.0
        #     pass
        
        csv_writer.writerow([Make, Model, Rating, Price])


csv_file.close()



