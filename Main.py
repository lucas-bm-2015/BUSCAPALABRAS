meme_dict = {
            "CRINGE":"Algo excepcionalmente raro o embarazoso",
            "LOL":"Una respuesta común a algo gracioso",
            "ROFL":"una respuesta a una broma",
            "SHEESH":"ligera desaprobación",
            "CREEPY":"aterrador, siniestro",
            "AGGRO":"ponerse agresivo/enojado",
            'GÜEY':'amigo desconocido'
            'WE':'amigo desconocido'
            "HUMANOIDE":'apariencia de humano pero por dentro es un robot'
            'BOLUDO':'palabra común de Argentina'
            }
word = input("BUSCAPALABRAS  
Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
   print(meme_dict[word])
else:
   print('en este momento no existe información')
