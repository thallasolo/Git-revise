temperature = int(input("Please enter the temperature: "))

if temperature < 0:
    print("It is frezzing outside, Wear atleast two jackets")
elif 0 <= temperature <= 18:
    print("Its cold outside,grab your sweater before stepping outside")
elif 20 <= temperature <= 29:
    print("its warm, Enjoy Your day")
elif temperature >= 30:
    print("Its buring outide 'Hot' ")