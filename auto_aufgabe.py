alter = -1 #Definiert die Variable alter mit dem Standardwert -1
while alter < 0: #while loop, läuft so lange bis eine positive Zahl eingegeben wurde
    userInput = input("Wie Alt sind sie ?: ")
    if userInput.isdigit(): #check, überprüft die eingabe auf eine Zahl
        alter = int(userInput)
        print(f"Du bist: {alter}") #Setzt die Positive Zahl als wert für Alter
        if 16 < alter < 18: #ist das Alter zwischen 16 und 18
            print("Du darfst am begleitenden Fahren mit 17 Jahren Teilnehmen.")
        elif alter >= 18: #ist die person mindestens 18 Jahre
            print("Du darfst Autofahren!")
        else:
            print("Leider bist du noch zu jung fürs Autofahren.") #Ausgabe, wenn alter unter 17 Jahre
    else:
        print("Bitte geben sie eine Positive Zahl ein!") #Ausgabe, wenn keine Positive Zahl eingegeben wurde
