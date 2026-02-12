import torch
import torch.nn as nn
import torch.nn.functional as F


# 1. Définissez une classe pour le réseau de neurones
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        # Définissez les couches ici
        self.conv1 = nn.Conv2d(in_channels=1, out_channels=16, kernel_size=5)
        self.conv2 = nn.Conv2d(in_channels=16, out_channels=32, kernel_size=5)
        self.fc1 = nn.Linear(32 * 4 * 4, 30)
        self.fc2 = nn.Linear(30, 10)
        self.pool = nn.MaxPool2d(kernel_size=2)
        self.activation = nn.ReLU()
        self.flatten = nn.Flatten()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # Implémentez le passage des données dans le réseau
        x = self.activation(self.conv1(x))
        x = self.pool(x)  # x.shape = (16, 12, 12)
        x = self.activation(self.conv2(x))
        x = self.pool(x)  # x.shape = (32, 4, 4)
        x = self.flatten(x)  # x.shape = (32 * 4 * 4)
        x = self.fc1(x)  # x.shape = (30)
        x = self.activation(self.fc2(x))  # x.shape = (10)
        return x


if __name__ == "__main__":
    # Instancie le réseau
    model = SimpleCNN()

    # Simule un passage avant avec des données factices
    dummy_input = torch.randn(1, 1, 28, 28)  # Batch de 1 images
    output = model(dummy_input)

    print("Shape de la sortie :", output.shape)
