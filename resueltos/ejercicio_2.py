def data():
  print('CONVERTIDOR DE CM A KM, M Y CM')
  cantidad = int(input('Escriba una distancia en centímetros: '))
  return cantidad
def cal(cantidad):
  if cantidad <= 0:
    print('Escriba una distancia mayor que cero.')
  else:
    km = cantidad  // 100000
    resto = cantidad % 100000
    mts = resto // 100
    resto = resto % 100
    cms = resto
    return km, mts, cms
def main(cantidad,km,mts,cms):
  print(f"{cantidad} centímetros son {km} km {mts} m {cms} cm.")
def ejercicio2():
    cantidad = data()
    km, mts, cms = cal(cantidad)
    main(cantidad,km,mts,cms)