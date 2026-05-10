# Calcularora-python
tipo= input ("Digite o tipo de operação: ").strip().lower()
A= float( input ("Digite o primeiro número: "))
B= float( input ("Digite o segundo número: "))

if tipo== ("adição"):
  resultado = A+B
  print (resultado)

elif tipo== ("subtração"):
  resultado = A-B
  print (resultado)

elif tipo== ("divisão") and B !=0:
  resultado = A/B
  print (resultado)

elif tipo== ("multiplicação"):
  resultado = A * B
  print (resultado)

else:
  print ("operação invalida")
