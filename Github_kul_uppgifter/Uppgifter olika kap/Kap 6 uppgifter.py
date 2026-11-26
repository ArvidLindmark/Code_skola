#Uppgift 1

#Fav_filmer = ["cars 1", "beemovie", "shrek 1" , "shrek 2"," cars 2" ]


#print(Fav_filmer)
#print(Fav_filmer[-1])
#print(Fav_filmer[0])

#############################################################################

#Uppgift 2

#Namn = []


#for x in range (5):
#  svar = input("skriv ett namn: ")
#   Namn.append(svar)
#   print(Namn)

##############################################################################

#Uppgift 3
#summa = 0

#tal = [1, 2, 3, 4, 5]

#for x in tal:
#    summa += x
#    print(summa)

###############################################################################'

#Uppgift 4

#färger = ["röd","grön","blå"]

#ny_färg = input("skriv in en färg")

#färger[1] = ny_färg 

#print(färger)

###################################################################################

#Uppgift 8

#ord = []

#for x in range (5):
#   nytt_ord = input("Skriv ett ord: ")
#   ord.append(nytt_ord)


#ord.sort()
#print(ord)
#ord.reverse()
#print(ord)

#########################################################################################

#Uppgift 9
#kunder = ["Lisa","Pelle","Jonas","Adam","Kim"]

#for x in range (5):
#    print(f"Nu bestjänas kund {kunder.pop(0)}")

#########################################################################################

#Uppgift 10

#mening = input("Skriv en mening: ")
#mening = mening.split()


#sökord = str(input("Skriv ett ord du vill hitta: "))
#print(f"ditt ord förekommer {mening.count(sökord)}")

###############################################################################################

#Uppgift 11
#import random

#tal = []
#jämmna = []
#udda = []

#for x in range (20):
#    slumpat_tal = random.randint(1, 50)
#    tal.append(slumpat_tal)

#for number in tal:
#    if number % 2 == 0:
#        jämmna.append(number)
#    else:
#        udda.append(number)

#print(jämmna)
#print(udda)