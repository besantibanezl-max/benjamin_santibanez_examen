import os
os.system("cls")

productos = {
    "M001": ["Alimento Premium", "comida", "DogPlus", 10, True, False],
    "M002": ["Arena Aglomerante", "higiene", "CatClean", 8, False, False],
    "M003": ["Snack Dental", "snack", "BiteJoy", 1, True, True],
    "M004": ["Shampoo Suave", "higiene", "PetCare", 0.5, False, True],
    "M005": ["Correa Nylon", "accesorio", "WalkPro", 0.3, True, False],
    "M006": ["Cama Mediana", "accesorio", "CozyPet", 2, False, False]
}

stock = {
    "M001": [32990, 12],
    "M002": [9990, 0],
    "M003": [5490, 25],
    "M004": [7990, 5],
    "M005": [11990, 7],
    "M006": [24990, 3]
}


def unidades_categoria(categoria):
    total= 0 
    for codigo in productos: 
        if productos [codigo][1].lower()== categoria.lower():
            total += stock [codigo][1]
    print("El total de unidades disponibles es: ", total)        

def busqueda_precio(p_min, p_max):
    lista= []

    for codigo in stock:
        precio= stock [codigo][0]
        unidades= stock[codigo][1]

        if precio >= p_min and precio <= p_max and unidades > 0 : 
            nombre= productos [codigo][0]
            lista.append (nombre+ "--"+ codigo)

    lista.sort()
    
    if len (lista)==0:
        print("No hay productos en ese rango de precios")
    else:
        print("los productos encontrados son: ", lista)


def actualizar_precio(codigo, nuevo_precio):
    codigo= codigo.upper()
    if codigo in stock:
        stock[codigo][0] = nuevo_precio
        return True
    else:
        return False


def agregar_producto(codigo,importado, nombre, categoria, marca, peso, cachorro, precio, unidades):
    codigo=codigo.upper()

    if codigo in productos: 
        return False
    
    productos[codigo] = [nombre, categoria, marca, peso, importado, cachorro]
    stock[codigo] = [precio, unidades]

    return True


def eliminar_producto(codigo):
    codigo = codigo.upper()

    if codigo in productos:
        del productos[codigo]
        del stock[codigo]
        return True

    return False



def validar_codigo(codigo):
    if codigo.strip() == "":
        return False
    
    if codigo.upper() in productos:
        return False
    
def validar_texto(texto):
    if texto.strip() == "":
        return False
    
def validar_peso(peso): 
    return peso > 0

def validar_sn(valor):
    return valor.lower() == "si" or valor.lower() == "no"


def validar_precio(precio):
    return precio > 0


def validar_unidades(unidades):
    return unidades >= 0



while True:
    os.system("Cls")

    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("=====================================")

    opcion=int(input("ingrese una opcion: "))

    if opcion == 1:
        categoria = input("Ingrese la categoria a consultar: ")
        unidades_categoria(categoria)

    elif opcion == 2:

        while True: 
            try:
                p_min = int(input("Ingrese el precio minimo: "))
                p_max = int(input("Ingrese el precio maximo"))

                if p_min <= p_max and p_min >= 0: 
                    break
                else:
                    print("Debe de ingresar un rango valido")
                    continue

            except: 
                print("Debe de ingresar un rango valido")
                continue
            
        busqueda_precio(p_min, p_max)

    elif opcion ==  3: 

        while True:
            codigo= input("Ingrese el codigo del producto: ")

            while True:
                try: 
                 precio= int(input)("ingrese el nuevo precio")
                 if precio > 0 : 
                     break
                 else:
                     print("EL precio debe ser mayor que cero")
                     
                except: 
                    print("Debe de ingresar un numero entero")

            if actualizar_precio(codigo, precio):
                print("Precio actualizado ")
            else:
                print("El codigo no existe")


            seguir= input("¿Desea actulizar el precio (SI/NO): ")

            if seguir.lower()== "n":
                break
    

    elif opcion == 4:
        codigo= input("Ingrese el codigo del producto: ")

        if not validar_codigo(codigo):
            print("Codigo invalido o ya existe")
            continue

        nombre=input("Ingrese el nombre: ")

        if not validar_texto(nombre):
            print("Nombre invalido")
            continue

        categoria = input("Ingrese la categoria: ")

        if not validar_texto(categoria):
            print("categoria invalida")
            continue
        marca = input("Ingrese marca: ")

        if not validar_texto(marca):
            print("Marca inválida.")
            continue

        try:
            peso = float(input("Ingrese peso (kg): "))
        except:
            print("Peso inválido.")
            continue

        if not validar_peso(peso):
            print("Peso inválido.")
            continue

        importado = input("¿Es importado? (si/no): ")

        if not validar_sn(importado):
            print("Debe ingresar s o n.")
            continue

        cachorro = input("¿Es para cachorro? (si/no): ")

        if not validar_sn(cachorro):
            print("Debe ingresar si o no.")
            continue

        try:
            precio = int(input("Ingrese precio: "))
        except:
            print("Precio inválido.")
            continue

        if not validar_precio(precio):
            print("Precio inválido.")
            continue

        try:
            unidades = int(input("Ingrese unidades: "))
        except:
            print("Unidades inválidas.")
            continue

        if not validar_unidades(unidades):
            print("Unidades inválidas.")
            continue

        importado = importado.lower() == "si"
        cachorro = cachorro.lower() == "si"

        if agregar_producto(codigo, nombre, categoria, marca, peso, importado, cachorro, precio, unidades):
            print("Producto agregado")
        else:
            print("El código ya existe")

    elif opcion == 5: 
        codigo = input("Ingrese el codigo del producto: ")

        if eliminar_producto(codigo):
            print("producto eliminado")
        else:
            print("El producto no existe")


    elif opcion == 6:

        print("Programa finalizado")
        break

    else:
        print("Debe seleccionar una opcion valida")













































