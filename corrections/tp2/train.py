import torch
from torch import nn
from corrections.tp2.model import SimpleNN
from corrections.tp2.data import mnist_dataloader
from corrections.tp2.tools import visualize_mnist_predictions
import time


# Define some hyper-parameters
LEARNING_RATE = 1e-3
BATCH_SIZE = 64
MAX_EPOCHS = 10


def train_loop(
    dataloader: torch.utils.data.DataLoader,
    model: torch.nn.Module,
    loss_fn,
    optimizer,
    epoch: int,
):
    start_time = time.time()

    total_loss = torch.tensor(0, dtype=torch.float)
    for X, y in dataloader:
        y_hat = model(X)  # Prédiction du réseau de neurones
        loss = loss_fn(y_hat, y)  # Calcul de l'erreur (y_hat, y)

        # Backpropagation (MaJ des poids du réseau)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()

        total_loss += loss.item()

    elapsed_time = time.time() - start_time
    print(
        f"Epoch {epoch} | Elapsed Time : {round(elapsed_time, 1)}s | Training Loss : {total_loss.round()}"
    )
    # Visualiser les prédictions à la fin de chaque époque
    visualize_mnist_predictions(model, epoch)


if __name__ == "__main__":
    # Instancier le model
    model = SimpleNN()

    # Instancier DataLoader
    dataloader = mnist_dataloader(batch_size=64)

    # Instancier la fonction de perte
    loss_fn = nn.CrossEntropyLoss()

    # Instancier l'optimiseur
    optimizer = torch.optim.SGD(model.parameters(), lr=LEARNING_RATE)

    # Lancer la boucle d'entrainement
    for epoch in range(MAX_EPOCHS):
        train_loop(dataloader, model, loss_fn, optimizer, epoch)
