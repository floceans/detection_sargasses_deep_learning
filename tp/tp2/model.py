import torch
import torch.nn as nn


# 1. Définissez une classe pour le réseau de neurones
class SimpleNN(nn.Module):
    def __init__(self):
        super().__init__()
        # Définissez les couches ici
        # Complétez les arguments de chaque couche
        self.flatten = nn.(_) # Pour aplatir les images
        self.fc1 = nn.Linear(____, ____)  # Couche d'entrée
        self.activation = nn.____()  # Fonction d'activation ReLU
        self.fc2 = nn.Linear(____, ____)  # Couche cachée
        self.output = nn.Linear(____, ____)  # Couche de sortie

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Implémentez le passage des données dans le réseau

        return x


if __name__ == "__main__":
    # Instancie le réseau
    model = SimpleNN()

    # Affiche l'architecture du modèle
    print(model)

    # Simule un passage avant avec des données factices
    dummy_input = torch.randn(1, 1, 28, 28)  # Batch de 1 images
    output = model(dummy_input)

    print("Shape de la sortie :", output.shape)
