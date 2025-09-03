file = open("Sample_File.txt" , "w")
file.write("My name is Ethan and I am 14 years old and I have just overwrite this file.")
file.close

file = open("Sample_File.txt" , "r")
print(file.read())
file.close
