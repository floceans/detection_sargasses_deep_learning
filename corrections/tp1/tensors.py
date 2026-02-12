import torch

# 1. Créez un Tensor de taille (3, 3) rempli de 1
# Remplacez ____ pour obtenir le bon résultat et récuperer la taille
tensor_a = torch.Tensor(3, 3)
tensor_a_shape = tensor_a.shape

print("Tensor shape :", tensor_a_shape)
print("Tensor initial :")
print(tensor_a)

# 2. Multipliez chaque élément du Tensor par 2
# Complétez l'opération suivante
tensor_b = tensor_a * 2

print("Tensor après multiplication :")
print(tensor_b)

# 3. Changez la forme du Tensor en une matrice de taille (9=3*3)
# Complétez la méthode de reshape
tensor_c = tensor_b.flatten()

print(f"Tensor après reshape : {tensor_c.shape}")
