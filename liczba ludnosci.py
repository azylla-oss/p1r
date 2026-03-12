import json
import matplotlib.pyplot as plt
import numpy as np

plik = open("ludnosc.json")
dane = json.load(plik)
plik.close()

wojewodztwo = input("Podaj wojewodztwo: ")
lista_ludnosc=[]
lista_powierzchnia=[]
lista_gestosc=[]

for rok in range(2013,2026):
    lista_gestosc.append(dane[str(rok)][wojewodztwo]["ludność"]/dane[str(rok)][wojewodztwo]["powierzchnia km2"])

for rok in range(2013,2026):
    lista_ludnosc.append(dane[str(rok)][wojewodztwo]["ludność"])
    lista_powierzchnia.append(dane[str(rok)][wojewodztwo]["powierzchnia km2"])

print(lista_ludnosc)
print(lista_powierzchnia)
print(lista_gestosc)

x_lata = np.array([2013,2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024,2025])
y_ludnosc = np.array(lista_ludnosc)
y_powierzchnia = np.array(lista_powierzchnia)
y_gestosc = np.array(lista_gestosc)

wykres_ludnosc, ax1 = plt.subplots()
ax1.set_ylabel('ludność')
ax1.set_xlabel('rok')
ax1.grid()
ax1.plot(x_lata, y_ludnosc)
# plt.show()
# plt.clf()

wykres_powierzchnia, ax2 = plt.subplots()
ax2.set_xlabel('rok')
ax2.set_ylabel('powierzchnia')
ax2.grid()
ax2.plot(x_lata, y_powierzchnia)
wykres_ludnosc.show()
wykres_powierzchnia.show()
plt.show()
