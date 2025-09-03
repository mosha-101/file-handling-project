file = open("Sample_File.txt" , "a")
file.write("Coding is my faviroute thing to do every day\nI want to learn how to program so as I can become a programmer")
file.close

file = open("Sample_File.txt" , "r")
print(file.read())
file.close
