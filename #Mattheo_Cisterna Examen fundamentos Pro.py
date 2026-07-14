#Mattheo_Cisterna Examen fundamentos Programacion

# =========== Sistema de gestion de tienda de mascotas =========

#-------------------------
# Diccionarios Iniciales
#-------------------------

productos = { 
    'M001' : ['Alimento Premium', 'Comida', 'Dogplus', 10.0, True, False],
    'M002' : ['Arena Aglomerante', 'Higiene', 'Catclean', 8.0, False, False],
    'M003' : ['Snack Dental', 'Snack', 'Bitejoy', 1.0, True, True],
    'M004' : ['Shampoo Suave', 'Higiene', 'Petcare', 0.5, False, True],
    'M005' : ['Correa Nylon', 'Accesorio', 'Walkpro', 0.3, True, False],
    'M006' : ['Cama Mediana', 'Accesorio', 'Cozypet', 2.0, False, False] 
}
Stock = {
    'M001' : [32990, 12],
    'M002' : [9990, 0],
    'M003' : [5490, 25],
    'M004' : [7990, 5],
    'M005' : [11990, 7],
    'M006' : [24990, 3]
}

#------------------
# Constantes
#------------------

Nombre = 0
Categoria = 1
Marca = 2
Peso = 3
Importado = 4
Cachorro = 5

Precio = 0
Unidades = 1

#===================================
#Funciones Generales
#===================================

def Mostrar_menu():
    print("""
          ============= Menu Principal ============
          1. Unidades Por Categoria
          2. Buscar Productos Por Precio
          3. Actualizar Precio
          4. Agregar Producto
          5. Eliminar Producto
          6. Salir
          ==========================================
          """)
    
def leer_opcion():
    while True:
        try:
            opcion = int (input("ingrese opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            
            print("Debe ingresar una opcion valida.")
        except ValueError:
            print("debe ingresar un numero.")

#=================================================
# Funciones De Apoyo
# ================================================     

def Buscar_codigo(codigo, diccionario):
    codigo = codigo.upper()
    return codigo in diccionario

#=====================================
# Validaciones
# ====================================

def  validar_codigo(codigo, productos_dict):
    codigo = codigo.upper()
    if codigo == "":
        return False
    return codigo not in productos_dict


def validar_nombre(nombre):
    return nombre.strip() != ""

def validar_categoria(categoria):
    return categoria.strip() != ""

def Validar_marca(marca):
    return marca.strip() != ""

def Validar_peso(valor):
    try:
        peso = float(valor)
        return peso > 0
    except ValueError:
        return False

def validar_booleano (valor):
    return valor.lower() in ["s", "n"]

def Validar_precio(valor):
    try:
        precio = int(valor)
        return precio > 0
    except ValueError:
        return False

def Validar_unidades(valor):
    try:
        Unidades = int (valor)
        return Unidades >=0
    except ValueError:
        return False

#============================================
#Unidades Por categoria
# ===========================================     

def unidades_categoria(categoria, productos_dict, stock_dict):
    categoria = categoria.lower()

    total_unidades = 0
    encontrados = []

    for codigo, datos in productos_dict.items():
        if datos[Categoria].lower() == categoria:
            encontrados.append(f"{datos[Nombre]}--{codigo}") 
            total_unidades += stockdict[codigo][Unidades] 

print("\nProductos encontrado:")

if len(encontrados) == 0:
    print("No existen productos para esa categoria.")
else:
    print(encontrado)
print("Total de unidades disponible:", total_unidades)

#===============================================
#Busqueda por precio 
#===============================================

def busqueda_precio(precio_min, precio_max, productos_dict, stock_dict):
    
    resultados = []

    for codigo, datos_stock in stock_dict, stock_dict():
        precio =  datos_stock[Precio]
        Unidades = datos_stock[Unidades]

        if precio_min <= precio <= precio_max and Unidades > 0:

            Nombre = productos_dict[codigo][Nombre]

            resultados.append ((nombre, codigo))

if len(resultados) == 0:

    print("No hay productos en ese rango de precios.")
else:

    resultados.sort()

    lista = []

    for nombre, codigo in resultados:
        lista.append(f"{nombre}--{codigo}")

    print("Productos encontrados:")
    print(lista)

#=========================================
# Actualizar precio
# ========================================

def actualizar_precio(codigo, nuevo_precio, stock_dict):

    codigo = codigo.upper()

    if codigo in stock_dict:

        stock_dict[codigo][Precio] = nuevo_precio

        return True
    return False


#========================================================
#agregar producto
#========================================================

def agregar_producto(
        codigo,
        nombre,
        categoria,
        marca,
        peso,
        importado,
        cachorro,
        precio,
        unidades,
        productos_dict,
        stock_dict):
    codigo = codigo.upper()

    if codigo in productos_dict:

        return False
    productos_dict[codigo] = [
        nombre,
        categoria,
        marca,
        peso,
        importado,
        cachorro
    ]

    stock_dict[codigo] = [
        precio,
        unidades
    ]

    return True

#====================================
#Eliminar Producto
#====================================

def eliminar_producto(codigo, productos_dict, stock_dict):

    codigo = codigo.upper()

    if codigo in productos_dict:

        del productos_dict[codigo]
        del stock_dict[codigo]

        return True
    return False

#================================
# Programa principal
#================================

def main():
    
    while True:

        Mostrar_menu()

        opcion = leer_opcion()

        #===================================
        # Opcion 1
        #===================================

        if opcion == 1:

            Categoria = input("Ingrese la categoria: ")

            unidades_categoria(Categoria, productos, Stock)

            #===================================
            #Opcion 2
            #===================================

        elif opcion == 2:

            while True:

                try:

                    Precio_min = int(input("Ingrese precio minimo: "))
                    Precio_max = int(input("Ingrese Precio maximo: "))

                    if  Precio_min >= 0 and Precio_max >= Precio_min:
                        break

                    print("el precio minimo debe ser menor o igual al maximo.")

                except ValueError:

                    print("Debe ingresar numeros enteros.")

                busqueda_precio(Precio_min, Precio_max, productos, Stock)

                #============================
                # Opcion 3
                #============================

        elif opcion == 3:
                
            while True:

                codigo = input ("Ingrese codigo del producto: ").upper()

                precio = input("Ingrese nuevo precio: ")

                if not Validar_precio(precio):

                    print("precio invalido")
                    continue

            actualizado = actualizar_precio(
                codigo,
                int(precio),
                Stock
            )

            if actualizado:
                print("precio actualizado correctamente.")
            else:
                print("el codigo no existe.")

            respuesta = input("¿actualizar otro precio? (s/n):").lower()

            if respuesta != "s":
                break

#==============================
# Opcion 4
# =============================                

    elif opcion == 4:
    
    codigo = input("codigo: ").upper()

    if not validar_codigo(codigo, productos):
        print("codigo invalido o ya existente")
    
    continue

