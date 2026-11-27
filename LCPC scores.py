'''
try:
    LCPC = open('C:\\Users\\Ali Jalloul\\SCORES.txt', 'r')
    #I created the file and saved it into my drive
    count = 0
    for line in LCPC:
        line = line.split(',')
        if line[1].strip().isdigit():
            score = int(line[1])
            count += 1
            if line[0] == 'Karim':
                print(line[1])
    print(count)
    LCPC.close()

except FileNotFoundError:
    print('File not found.')
'''

import os
try:
    LCPC = open('C:\\Users\\Ali Jalloul\\SCORES.txt', 'r')
    Temp = open('C:\\Users\\Ali Jalloul\\Temp.txt', 'w')
    Pass = open('C:\\Users\\Ali Jalloul\\Pass.txt', 'w')
    for line in LCPC:
        line = line.split(',')
        if line[0].strip() == 'Maya':
            Temp.write(line[0] + ',' + str(88) + '\n')
            Pass.write(line[0] + '\n')
        elif line[1].strip().isdigit() and int(line[1].strip()) >= 60 and line[0].strip() != 'Nour':
            Temp.write(line[0] + ',' + line[1])
            Pass.write(line[0])
        
    LCPC.close()
    Temp.close()
    Pass.close()    
    os.remove('C:\\Users\\Ali Jalloul\\SCORES.txt')
    os.rename('C:\\Users\\Ali Jalloul\\Temp.txt', 'C:\\Users\\Ali Jalloul\\SCORES.txt')
    
    

except FileNotFoundError:
    print('File not found.')

try:
    LCPC = open('C:\\Users\\Ali Jalloul\\PASS.txt', 'r')
    for line in LCPC:
        print(line.strip())
    LCPC.close()
except FileNotFoundError:
    print('File not found.')