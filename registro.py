#Importación de dataclasses, para hacer la clase cliente  más legible, mantenible y reutilizable
from dataclasses import dataclass

#Datos que se piden en el registro de clientes
@dataclass
class Cliente:
    nombre: str
    edad: int
    correo: str

    def resumen(self) -> str:
        return f"Nombre: {self.nombre}\nEdad: {self.edad}\nCorreo: {self.correo}"

#Validación datos, retorno tupla
def validar_datos(nombre, edad, correo):

    print("Validando datos...")
    try:
        # Validar nombre: debe ser texto y no vacío
        if type(nombre) != str:
            return False, "Error de tipo: el nombre debe ser texto.", None
        if not nombre.strip():
            return False, "Error: el nombre no puede estar vacío.", None

        # Edad
        try:
            edad_int = int(edad)
        except Exception:
            return False, "Error de tipo: la edad debe ser un número entero.", None

        if edad_int <= 0:
            return False, "Error de valor: la edad debe ser mayor que cero.", None

        # Correo
        if type(correo) != str:
            return False, "Error de tipo: el correo debe ser texto.", None
        if "@" not in correo or correo.startswith("@") or correo.endswith("@"):
            return False, "Error de formato: el correo debe contener '@' en posición válida.", None

    except Exception as e:
        #Capturamos cualquier error inesperado aquí
        return False, f"Error inesperado: {e}", None

    finally:
        # Mensaje final que siempre se muestra
        print("Registro finalizado de validación.")

    # Retorno de datos limpios, después de validación
    datos = {"nombre": nombre.strip(), "edad": edad_int, "correo": correo.strip()}
    return True, "Datos válidos.", datos

def agregar_cliente(registro):
    """Pide datos por consola, valida y agrega al registro si son válidos y no duplicados."""
    nombre = input("Nombre: ").strip()
    edad_input = input("Edad: ").strip()
    correo = input("Correo: ").strip()

    valido, mensaje, datos = validar_datos(nombre, edad_input, correo)
    print(mensaje)
    if valido:
        # Verificar duplicado por nombre
        nombre_normalizado = datos["nombre"].lower()
        existe = any(c.nombre.lower() == nombre_normalizado for c in registro)
        if existe:
            print("No se agregó el cliente: ya existe un cliente con ese nombre en el registro.")
            return
        cliente = Cliente(datos["nombre"], datos["edad"], datos["correo"])
        registro.append(cliente)
        print("Cliente agregado al registro.")
    else:
        print("No se agregó el cliente.")

def buscar_cliente_por_nombre(registro):
    """Pide un nombre y muestra resumen del primer cliente encontrado (si hay coincidencias)."""
    if not registro:
        print("El registro está vacío.")
        return
    nombre_buscar = input("Escribe el nombre completo y exacto a buscar: ").strip()
    encontrados = [c for c in registro if c.nombre == nombre_buscar]
    if not encontrados:
        print("No se encontraron clientes con ese nombre.")
    else:
        print(f"Se encontraron {len(encontrados)} coincidencia(s). Mostrando la primera:")
        print(encontrados[0].resumen())

#Listado completo de clientes registrados
def listar_clientes(registro):
    if not registro:
        print("No hay clientes registrados.")
        return
    print(f"Listado de {len(registro)} cliente(s):")
    for i, c in enumerate(registro, start=1):
        print(f"\nCliente #{i}")
        print(c.resumen())

def main():
    registro = []  # lista en memoria de instancias Cliente

    while True:
        print("\n Registro de Clientes ")
        print(" Menú (Escribe sólo el número de la opción elegida) ")
        print("1) Agregar cliente")
        print("2) Resumen de cliente (buscar por nombre)")
        print("3) Lista general de clientes")
        print("4) Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            agregar_cliente(registro)
        elif opcion == "2":
            buscar_cliente_por_nombre(registro)
        elif opcion == "3":
            listar_clientes(registro)
        elif opcion == "4":
            print("Saliendo. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Intenta de nuevo.")

if __name__ == "__main__":
    main()
