# (naam in 4pp.csv, provincie, naam op de site)
G = 'Gelderland'
DORPEN = [(n, G, n) for n in '''Lent|Groesbeek|Heilig Landstichting|Berg en Dal|Ubbergen|Ooij|Leuth|Kekerdom|Millingen aan de Rijn|Malden|Heumen|Overasselt|Nederasselt|Wijchen|Niftrik|Balgoij|Leur|Hernen|Bergharen|Batenburg|Beuningen|Weurt|Ewijk|Winssen|Druten|Horssen|Deest|Afferden|Puiflijk|Dreumel|Alphen|Maasbommel|Altforst|Appeltern|Boven-Leeuwen|Beneden-Leeuwen|Wamel|Bemmel|Haalderen|Doornenburg|Angeren|Gendt|Huissen|Driel|Heteren|Randwijk|Zetten|Hemmen|Andelst|Herveld|Valburg|Homoet|Slijk-Ewijk'''.split('|')]
DORPEN.insert(5, ('Beek-Ubbergen', G, 'Beek-Ubbergen'))
