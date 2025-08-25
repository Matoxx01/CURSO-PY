def get_product(**datos):
    print(datos["id"], datos["name"])

get_product(id="23",        # Si o si  con las '**' hay que poner el
            name="iPhone",  # nombre del argumento, en este caso 'id'
            precio='$400')