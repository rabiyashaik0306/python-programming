def count_file_details(filename):
    num_chars = 0
    num_words = 0
    num_lines = 0

    with open(filename, 'r') as file:
        for line in file:
            num_lines += 1
            num_chars += len(line)
            num_words += len(line.split())

    print(f"Number of characters: {num_chars}")
    print(f"Number of words: {num_words}")
    print(f"Number of lines: {num_lines}")


filename = "example.txt"
count_file_details(filename)