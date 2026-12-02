#Buying pen and finding remaining balance
pen = 8
balance = 100
buying = 100//8
print("No.of pens purchased: ",buying)
remainder = 100 % 8
print("Remaining balance:",remainder)


print("-------------------------------------")
#Buying pencils and finding remaining balance
pencils = 6
balance = 97
buying = 97//6
print("No.of pencils purchased: ",buying)
remainder = 97 % 6
print("Remaining balance:",remainder)

print("-------------------------------------")

#Buying pens and pencils  and remaining balance

amt = int(input())
pen = 5
pencil = 2
pens_bought = amt // pen
rem_amt = amt % pen
pencil_bought = rem_amt // pencil
last_amt = rem_amt  % pencil
print(pens_bought , pencil_bought , last_amt)
