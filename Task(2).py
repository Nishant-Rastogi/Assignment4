text = input("Enter text to write to the file: ")
try:
    with open("output.txt", "xt") as fh:
        fh.write(text + "\n")
        print("Data successfully written to 'output.txt'.\n")
except FileExistsError:
    pass
ad_text = input("Enter additional text to append: ")
with open("output.txt", "at") as fh:
    fh.write(ad_text + "\n")
    print("Data successfully appended.\n")
print("Final content of 'output.txt': ")
with open("output.txt", "r") as fh:
    print(fh.read())