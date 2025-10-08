print("Välkommen till ett quiz om programmering!\n")

poang = 0

frågor = [
    ("Vem var den första programmeraren?", 
     ["A) Grace Hopper", "B) Ada Lovelace", "C) Margaret Hamilton"], "b"),
    
    ("Vilken organisation jobbade Margaret Hamilton för?", 
     ["A) Microsoft", "B) NASA", "C) Apple"], "b"),
    
    ("Vilket programmeringsspråk utvecklade Grace Hopper?", 
     ["A) Python", "B) COBOL", "C) Java"], "b"),
    
    ("På vilket årtionde började PC-revolutionen?", 
     ["A) 1950-talet", "B) 1940-talet", "C) 2000-talet"], "b")
]

for i, (fråga, alternativ, rätt_svar) in enumerate(frågor, 1):
    print(f"{i}. {fråga}")
    for alt in alternativ:
        print(alt)
    svar = input("Ditt svar (a/b/c): ").lower()
    if svar == rätt_svar:
        print("Rätt!\n")
        poang += 1
    else:
        print(f"Fel, rätt svar är {rätt_svar.upper()}) {alternativ[ord(rätt_svar) - 97][3:]}\n")

print(f"Du fick {poang} av {len(frågor)} möjliga poäng!")
