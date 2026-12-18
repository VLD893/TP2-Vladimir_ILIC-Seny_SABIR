import csv

donnees=[]
with open('Donnees.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        donnees.append(row)

altitude=[float(donnees[i+1][3]) for i in range(len(donnees)-1)]
pression=[float(donnees[i+1][8]) for i in range(len(donnees)-1)]

sommet=0
for i in range(len(altitude)):
    if altitude[i]>altitude[sommet]:
        sommet=i


print('Nombre de relevés :',len(altitude))
print('Premier relevé :',altitude[0],'m et',pression[0],'hPa')
print('Au sommet :',altitude[sommet],'m et',pression[sommet],'hPa')

diminution = pression[0] - pression[sommet]
pourcentage = (diminution / pression[0]) * 100

print('Diminution de la pression :',round(diminution,1),'hPa')
print('Diminution en pourcentage :',round(pourcentage,1),'%')

from matplotlib import pyplot as plt

plt.figure(figsize=(9,5))
plt.scatter(altitude,pression,color='teal',s=14,label='Mesures du ballon')
plt.scatter(altitude[sommet],pression[sommet],color='darkorange',s=65,label='Sommet')

plt.title("Pression atmosphérique en fonction de l'altitude")
plt.ylabel('Pression (hPa)')
plt.xlabel('Altitude (m)')
plt.grid(alpha=0.25)
plt.legend()
plt.tight_layout()
plt.savefig('pression_altitude.png',dpi=160)
plt.show()
