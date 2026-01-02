import csv

def add_device():
    with open('peripheral.csv', 'a', newline='') as file:
        id = input('Enter id: ')
        name = input('Enter name: ')
        pr = float(input('Enter the price: '))

        row = [id, name, pr]
        writer = csv.writer(file)
        writer.writerow(row)

add_device()
