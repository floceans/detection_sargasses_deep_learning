import torch
import torch.nn as nn


# 1. Définissez une classe pour le réseau de neurones convolutionnel
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        # Définissez les couches ici
        self.conv1 = nn.Conv2d(in_channels=____, out_channels=____, kernel_size=____)
        self.conv2 = nn.Conv2d(in_channels=____, out_channels=____, kernel_size=____)
        self.fc1 = nn.Linear(____, ____)
        self.pool = nn.MaxPool2d(kernel_size=____)
        self.activation = ____
        self.flatten = ____

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Implémentez le passage des données dans le réseau

        return x


if __name__ == "__main__":
    # Instancie le réseau
    model = SimpleCNN()

    # Simule un passage avant avec des données factices
    dummy_input = torch.randn(1, 1, 28, 28)  # Batch de 1 images
    output = model(dummy_input)

    print("Shape de la sortie :", output.shape)
