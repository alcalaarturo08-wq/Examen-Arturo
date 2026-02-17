def data():
  numero1 = float(input("Escriba un número: "))
  numero2 = float(input("Escriba otro número: "))
  return numero1, numero2
def cal(numero1, numero2):
  if numero1 == numero2:
    print('Los dos números son iguales')
  else:
    if numero1 > numero2:
      print(f'Menor: {numero2}',end=';')
    elif numero1 < numero2:
      print(f'Mayor:{numero1}',end=';')
  return numero1, numero2
def llama(numero1, numero2):
  if numero2 > numero1:
    print(f'Menor: {numero2}',end=';')
  elif numero2 < numero1:
    print(f'Mayor:{numero1}')
def ejercicio1():
    numero1, numero2 = data()
    numero1, numero2 = cal(numero1, numero2)
    llama(numero1, numero2)