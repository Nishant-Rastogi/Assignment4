try:
    with open('sample.txt','xt') as fh:
        fh.write("This is a sample text file.\n")
        fh.write("It contains multiple lines.")
except FileExistsError:
    pass
try:
    with open('sample.txt','rt') as fhh:
        print("Reading file content: ")
        for line_no, line in enumerate(fhh, start=1):
            print(f"Line{line_no}: {line.strip()}")
except FileNotFoundError:
    print("Error:the file 'sample.txt' was not found.")

