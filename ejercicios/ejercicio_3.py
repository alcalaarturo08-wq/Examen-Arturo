def data():
  x=float(input("introduce tu peso(en Kg):"))
  y=float(input("introduce tu estatura(en metros):"))
  return x,y
def cal(x,y):
  IMC=x/((y)**2)
  return IMC
def llama(IMC):
  print("tu indice de masa corporal es de:",IMC)
  print("tu nivel de peso es de alguien :")
  if IMC<18.4:
    print("bajo de peso")
  elif 18.5<IMC<24.9:
    print("normal")
  elif 25<IMC<29.9:
    print("con sobrepeso")
  elif IMC>30:
    print("con obesidad")
def ejercicio3():
    x,y=data()
    IMC=cal(x,y)
    llama(IMC)