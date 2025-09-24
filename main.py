meme_dict = {
            "CRINGE": "Qualcosa di eccezionalmente strano o imbarazzante",
            "LOL": "Una risposta comune a qualcosa di divertente",
            "SHEESH": "una leggera disapprovazione",
            "CREAPY": 'qualcosa di spaventoso',
            "IDK": "una risposta per dire che non lo sai"
            }
parola = input("Scrivi una parola che non capisci (usa solo lettere maiuscole!): ")
if parola in meme_dict.keys():
    print(meme_dict[parola])
else:
    print("La parola richiesta non è disponibile sul vocabolario")
