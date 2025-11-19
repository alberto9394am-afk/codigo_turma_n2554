valor3 = input('Digite um número: ')
while True:
  try:
    valor3 = float(valor3)
    print(valor3)
    break
  except ValueError as error:
    print(error)
    valor3 = input('Digite o valor: ')
