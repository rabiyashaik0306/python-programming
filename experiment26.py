def reverse_lines(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()

        for line in lines:
            print(line.strip()[::-1])


reverse_lines('yourfile.txt')


with open('yourfile.txt', 'r') as myfile:
    data = myfile.read()

data_1 = data[::-1]

with open('output.txt', 'w') as f1:
    f1.write(data_1)