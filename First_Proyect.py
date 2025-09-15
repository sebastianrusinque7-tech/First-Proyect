words_dict = {
            "Quihubo": "forma de saludar a una persona que - hubo",
            "Caremonda": "mascara con forma de elefante de colores que se usa en el festival de barranquilla",
            "Vacano": "algo que esta emocionante o agrabable a tus ojos",
            "Juepuerca": "es una 'groseria' hijo de puerca"
            }

words = input("Escribe la palabra que no conoscas")
if words in words_dict.keys():
    print(words_dict[words])
else:
    print("no encontramos tu palabra")
