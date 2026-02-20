from bs4 import BeautifulSoup
import requests
import csv
import re
from time import sleep
from tqdm import tqdm
import pandas as pd



URL='https://www.netcarshow.com'
page = requests.get(URL)
soup = BeautifulSoup(page.content, "html.parser")
Makes = []
print(soup.title)
# for container in soup.find('div', class_='make').find_all('a', href=True):
#     # Extract the href attribute and append it to Makes
#     Makes.append(container['href'])
#     print(container['href'])
# Makes.append(soup.find('div', id_='Makes').find('a', href=True,)['href'])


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





