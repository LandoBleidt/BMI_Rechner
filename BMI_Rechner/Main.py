weight1 = input ("Geben Sie die Größe von Person 1 in Metern ein: ")
height1 = input ("Geben Sie das Gewicht von Person 1 in Kilogramm ein: ")
weight2 = input ("Geben Sie die Größe von Person 2 in Metern ein: ")
height2 = input ("Geben Sie das Gewicht von Person 2 in Kilogramm ein: ")
untergewicht = 18.5
normalgewicht = 24.9
übergewicht = 29.9
adipositas = 30.0
bmi1 = float(height1) / (float(weight1) * float(weight1))
bmi2 = float(height2) / (float(weight2) * float(weight2))


if bmi1 < untergewicht:
    print ("Der BMI von Person 1 ist " + str(bmi1) + ", Person1 hat Untergewicht.")
elif untergewicht <= bmi1 <= normalgewicht:
    print ("Der BMI von Person 1 ist " + str(bmi1) + ", Person1 hat Normalgewicht.")
elif normalgewicht < bmi1 <= übergewicht:
    print ("Der BMI von Person 1 ist " + str(bmi1) + ", Person1 hat Übergewicht.")
elif bmi1 >= adipositas:
    print ("Der BMI von Person 1 ist " + str(bmi1) + ", Person1 hat Adipositas.")
if bmi2 < untergewicht:
    print ("Der BMI von Person 2 ist " + str(bmi2) + ", Person2 hat Untergewicht.")
elif untergewicht <= bmi2 <= normalgewicht:
    print ("Der BMI von Person 2 ist " + str(bmi2) + ", Person2 hat Normalgewicht.")
elif normalgewicht < bmi2 <= übergewicht:
    print ("Der BMI von Person 2 ist " + str(bmi2) + ", Person2 hat Übergewicht.")
elif bmi2 >= adipositas:
    print ("Der BMI von Person 2 ist " + str(bmi2) + ", Person2 hat Adipositas.")
else:
    print ("Ungültige Eingabe.")
print("Danke fürs Benutzen des BMI Rechners!")

# Ende des Programms


