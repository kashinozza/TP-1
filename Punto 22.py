def usar_la_fuerza(mochila, objetos_sacados=0):
    if len(mochila)==0:
        return [False, objetos_sacados]
    
    else:
        siguiente_objeto = mochila.pop()

        if siguiente_objeto == "sable de luz":
            return [True, objetos_sacados+1]
        else:
            return usar_la_fuerza(mochila, objetos_sacados+1)

jedi_promedio = ["cuaderno de viaje", "botella", "sable de luz", "abrigo"]

print(usar_la_fuerza(jedi_promedio))