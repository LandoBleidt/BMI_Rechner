# BMI Rechner für 2 Personen

# Eingabe Person 1
groesse1 = float(input("Geben Sie die Größe von Person 1 in Metern ein: "))
gewicht1 = float(input("Geben Sie das Gewicht von Person 1 in Kilogramm ein: "))

# Eingabe Person 2
groesse2 = float(input("Geben Sie die Größe von Person 2 in Metern ein: "))
gewicht2 = float(input("Geben Sie das Gewicht von Person 2 in Kilogramm ein: "))

# BMI Grenzwerte
UNTERGEWICHT = 18.5
NORMALGEWICHT = 24.9
UEBERGEWICHT = 29.9

# BMI berechnen (Gewicht / Größe²)
bmi1 = gewicht1 / (groesse1 * groesse1)
bmi2 = gewicht2 / (groesse2 * groesse2)

# Ergebnis Person 1
if bmi1 < UNTERGEWICHT:
    print(f"Der BMI von Person 1 ist {bmi1:.2f}, Person 1 hat Untergewicht.")
elif bmi1 <= NORMALGEWICHT:
    print(f"Der BMI von Person 1 ist {bmi1:.2f}, Person 1 hat Normalgewicht.")
elif bmi1 <= UEBERGEWICHT:
    print(f"Der BMI von Person 1 ist {bmi1:.2f}, Person 1 hat Übergewicht.")
else:
    print(f"Der BMI von Person 1 ist {bmi1:.2f}, Person 1 hat Adipositas.")

# Ergebnis Person 2
if bmi2 < UNTERGEWICHT:
    print(f"Der BMI von Person 2 ist {bmi2:.2f}, Person 2 hat Untergewicht.")
elif bmi2 <= NORMALGEWICHT:
    print(f"Der BMI von Person 2 ist {bmi2:.2f}, Person 2 hat Normalgewicht.")
elif bmi2 <= UEBERGEWICHT:
    print(f"Der BMI von Person 2 ist {bmi2:.2f}, Person 2 hat Übergewicht.")
else:
    print(f"Der BMI von Person 2 ist {bmi2:.2f}, Person 2 hat Adipositas.")

print("Danke fürs Benutzen des BMI Rechners!")
