import time
My_time = input("Entrer time in secundS: ")
My_time = int(My_time)
indice = 0
while indice <= My_time:
    i = My_time-indice

    seconds = i % 60
    minutes = int(i/60)
    hours = int(i/3600)

    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

    indice= indice+1