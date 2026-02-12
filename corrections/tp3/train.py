import torch
from torch import nn
from corrections.tp3.model import SimpleCNN
from corrections.tp3.data import mnist_dataloader
import time

# Détecter le device disponible (GPU ou CPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Define some hyper-parameters
LEARNING_RATE = 1e-3
BATCH_SIZE = 64
MAX_EPOCHS = 10


def train_loop(
    train_dataloader: torch.utils.data.DataLoader,
    test_dataloader: torch.utils.data.DataLoader,
    model: torch.nn.Module,
    loss_fn,
    optimizer,
    epoch: int,
):
    start_time = time.time()

    model.train()  # Met le modèle en mode entraînement
    train_loss, count = 0.0, 0
    for X, y in train_dataloader:
        X, y = X.to(device), y.to(device)

        y_hat = model(X)  # Prédiction du réseau de neurones
        loss = loss_fn(y_hat, y)  # Calcul de l'erreur (y_hat, y)

        # Backpropagation (MaJ des poids du réseau)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        train_loss += loss.item()
        count += X.shape[0]
    train_loss /= count
    elapsed_time = time.time() - start_time

    # Testing the model
    model.eval()
    with torch.no_grad():
        test_loss, count = 0.0, 0
        for X, y in test_dataloader:
            # Déplacer les données vers le dispositif
            X, y = X.to(device), y.to(device)

            y_hat = model(X)  # Prédiction du réseau de neurones
            loss = loss_fn(y_hat, y)  # Calcul de l'erreur (y_hat, y)
            test_loss += loss.item()
            count += X.shape[0]
    test_loss /= count

    print(
        f"Epoch {epoch} | Elapsed Time : {round(elapsed_time, 1)}s | Training Loss : {train_loss:.4f} | Testing Loss : {test_loss:.4f}"
    )


if __name__ == "__main__":
    # Instancier le modèle
    model = SimpleCNN().to(device)  # Déplacer le modèle sur le dispositif

    # Instancier DataLoader
    train_dataloader, test_dataloader = mnist_dataloader(batch_size=64)

    # Instancier la fonction de perte
    loss_fn = nn.CrossEntropyLoss()

    # Instancier l'optimiseur
    optimizer = torch.optim.SGD(model.parameters(), lr=LEARNING_RATE)

    # Lancer la boucle d'entraînement
    for epoch in range(MAX_EPOCHS):
        train_loop(
            train_dataloader=train_dataloader,
            test_dataloader=test_dataloader,
            model=model,
            loss_fn=loss_fn,
            optimizer=optimizer,
            epoch=epoch,
        )
