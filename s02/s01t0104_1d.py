#xd
#
#
#
from array import array as arr

from s01t0102_1d import print_array

my_array = arr('i',[2,10,15,20,10])

print("---- Antes de la Eliminacion ----")
print_array(my_array)

# Eliminacion 
try:
    my_array.remove(100) 
except :
    print(f"No se encontro en el arreglo") 
print("---- Despues de la Eliminacion ----")
print_array(my_array)

#print("---- Despues de un append ----")
#my_array.append(1000)
#print_array(my_array)

#print ("---- Simular un append con insert ----")
#my_array.insert(len(my_array), 90000)
#print_array(my_array)