import csv

donnees=[]
with open('Donnees.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        donnees.append(row)


altitude=[float(donnees[i+1][3]) for i in range(len(donnees)-1)]
temperature=[float(donnees[i+1][6]) for i in range(len(donnees)-1)]

sommet=0
froid=0
for i in range(len(altitude)):
    if altitude[i]>altitude[sommet]:
        sommet=i
    if temperature[i]<temperature[froid]:
        froid=i

print('Nombre de relevés :',len(altitude))
print('Premier relevé :',altitude[0],'m et',temperature[0],'°C')
print('Au sommet :',altitude[sommet],'m et',temperature[sommet],'°C')
print('Température minimale :',temperature[froid],'°C à',altitude[froid],'m')

ecart = temperature[sommet] - temperature[froid]
print('Écart entre la température au sommet et le minimum :',round(ecart,1),'°C')

from matplotlib import pyplot as plt

plt.figure(figsize=(9,5))
plt.scatter(altitude,temperature,color='teal',s=14,label='Mesures du ballon')
plt.scatter(altitude[sommet],temperature[sommet],color='darkorange',s=65,label='Sommet')
plt.scatter(altitude[froid],temperature[froid],color='navy',s=65,label='Température minimale')

plt.title("Température extérieure en fonction de l'altitude")
plt.ylabel('Température extérieure (°C)')
plt.xlabel('Altitude (m)')
plt.grid(alpha=0.25)
plt.legend()
plt.tight_layout()
plt.savefig('temperature_altitude.png',dpi=160)
plt.show()
