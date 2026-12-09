def sort_words(input_file,output_file):
    with open(input_file,'r') as file:
        words=file.read().split()
        words=[word.lower() for word in words]
        words.sort()
        with open(output_file,'w') as file:
            for word in words:
                file.write(word+'n')
input_file='source.txt' 
output_file='sorted_words.txt '
sort_words(input_file,output_file)
                