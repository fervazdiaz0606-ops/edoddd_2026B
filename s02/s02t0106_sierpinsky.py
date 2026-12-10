from array import array as arr

# Parametros de mi cuadricula 
rows = 8
column = 2 * rows - 1

# Creando la reticula 
matrix = []
# Construyendo el grid
for row in range(rows):
  new_row = arr('i', [0] * column)
  matrix.append(new_row)

# Validando la construccion del grid 
print(f"Cantidad de filas: {len(matrix)}")
print(f"Cantidad de columnas: {len(matrix)}")

for row in matrix:
  print(list(row))