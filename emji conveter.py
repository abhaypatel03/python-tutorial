
mes = input("Enter message: ")

mes = mes.replace(":)", "")
mes = mes.replace(":(", "")
mes = mes.replace(":D", "")
mes = mes.replace(";", "")

print(mes)