#Type conversions:
#-----------------

print("Type conversions:")
print("1. Implicit Type conversions")
n1 = 10
n2 = 5.25
n3 = n1 + n2
print(n3)

print(type(n1), type(n2), type(n3))

print("--------------------------------------")

print("2. Explicit Type conversions")
a,b = 10,4
c = a/b
print(int(c)) #converting into integer


print("-----------------------------------------------")

#After decimal if more than 16 - 9's it will round

print(int(2.99999999999999999))
print("Integer to another datatype conversions")
num = 10

print(type(num) , num)
float_val = float(num)
str_val = str(num)
bool_val = bool(num)
print(float_val, type(float_val))
print(str_val , type(str_val))
print(bool_val , type(bool_val))

#print(list(num)) - TypeError
print("---------------------------------------------------")
print("converting from Float to int, string, boolean typeconversions")
val = 4.56
print(val, type(val))
int_val = int(val)
print(int_val , type(int_val))
str_val = str(val)
print(str_val , type(str_val))
bool_val = bool(val)
print(bool_val, type(bool_val))

print("---------------------------------------------------")
print("Converting from String type integer value to int, float, bool, list, tuple, and set type conversions")
s="12345"
print(s,type(s))
print(int(s), type(int(s)))
print(float(s), type(float(s)))
print(bool(s), type(bool(s)))
print(list(s), type(list(s)))
print(tuple(s), type(tuple(s)))
print(set(s), type(set(s)))



print("---------------------------------------------------")
print("Converting from String type str value to bool,\= list, tuple, and set type conversions")
s="Teja Kalluri"
print(s,type(s))
#print(int(s), type(int(s)))
#print(float(s), type(float(s)))
print(bool(s), type(bool(s)))
print(list(s), type(list(s)))
print(tuple(s), type(tuple(s)))
print(set(s), type(set(s)))
































