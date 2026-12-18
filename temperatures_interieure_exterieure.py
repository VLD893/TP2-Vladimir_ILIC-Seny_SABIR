import csv

donnees=[]
with open('Donnees.csv',newline='') as csvfile:
    reader=csv.reader(csvfile,delimiter=';')
    for row in reader:
        donnees.append(row)

altitude=[float(donnees[i+1][3]) for i in range(len(donnees)-1)]
temp_int=[float(donnees[i+1][5]) for i in range(len(donnees)-1)]
temp_ext=[float(donnees[i+1][6]) for i in range(len(donnees)-1)]

from matplotlib import pyplot as plt

plt.figure(figsize=(10,5.6))

plt.scatter(altitude,temp_int,color='crimson',s=18,alpha=0.8,label='Intérieur de la nacelle')
plt.scatter(altitude,temp_ext,color='royalblue',s=18,alpha=0.8,label='Extérieur de la nacelle')

plt.title("Températures intérieure et extérieure en fonction de l'altitude",fontsize=15,pad=14)
plt.xlabel('Altitude (m)',fontsize=12)
plt.ylabel('Température (°C)',fontsize=12)
plt.yticks(range(-50,51,10))
plt.grid(alpha=0.25)
plt.axhline(0,color='gray',linewidth=0.8)
plt.legend(loc='upper right',fontsize=11,markerscale=1.6)
plt.tight_layout()
plt.savefig('temperatures_interieure_exterieure.png',dpi=180)
plt.show()
