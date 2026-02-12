from sargasses.dataset import SargassesDataset
from sargasses.model import MyModel

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
import time
from tqdm import tqdm
import matplotlib.pyplot as plt
from pathlib import Path
from typing import List

# TODO: first fill the TODOs of the dataset.py and model.py file
# Then complete the TODOs in this file and execute it

# Detect the available device (GPU or CPU)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# TODO: Define some hyper-parameters
LEARNING_RATE = ...
BATCH_SIZE = ...
MAX_EPOCHS = ...
EXPERIMENT_NAME = "experiment_1"


# Define your training loop
def train_loop(
    train_dataloader: torch.utils.data.DataLoader,
    test_dataloader: torch.utils.data.DataLoader,
    model: torch.nn.Module,
    loss_fn,
    optimizer,
    epoch: int,
)-> dict:
    start_time = time.time()

    # TODO: Train the model and compute the train loss
    # ...
    # train_loss = ...


    # TODO: Test the model and compute the test loss
    # ...
    # test_loss = ...

    elapsed_time = time.time() - start_time
    print(
        f"Epoch {epoch} | Elapsed Time : {round(elapsed_time, 1)}s | \
            Training Loss : {train_loss:.4f} | Test Loss : {test_loss:.4f}"
    )
    return {"train_loss":train_loss, "test_loss": test_loss}


def plot_losses(train_losses: List[float], test_losses: List[float], dest_path: Path):
    """ Plot the train and test losses and save the figure """
    plt.plot(train_losses, label="Train")
    plt.plot(test_losses, label="Test")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.legend()
    plt.savefig(dest_path)
    plt.close()

def plot_prediction_and_target(y_pred, y_true, dest_path: Path):
    """ Plot the prediction and target masks and save the figure """
    fig, axs = plt.subplots(1, 2, figsize=(12, 8))
    image = axs[0].imshow(y_pred, vmin=0, vmax=1, cmap="gist_yarg")
    axs[1].imshow(y_true, vmin=0, vmax=1, cmap="gist_yarg")
    fig.colorbar(
        image,
        ax=axs,
        orientation="horizontal",
        fraction=0.05,
        location="bottom",
        shrink=0.7,
    )
    axs[0].set_title("Prediction")
    axs[1].set_title("Target")
    plt.savefig(dest_path)
    plt.close()


# TODO: Create an instance of the SargassesDataset
train_dataset = ...
test_dataset = ...

# TODO: Create an instance of your model
model = ...

# TODO: Create DataLoaders for the datasets
train_dataloader = ...
test_dataloader = ...

# TODO: Define loss function and optimizer
criterion = ...
optimizer = ...

# Training loop on the epochs
train_losses, test_losses = [], []
for epoch in range(MAX_EPOCHS):
    dict_metrics = train_loop(
        train_dataloader, test_dataloader, model, criterion, optimizer, epoch
    )
    train_losses.append(dict_metrics["train_loss"])
    test_losses.append(dict_metrics["test_loss"])

    dest_dir = Path(f"logs/{EXPERIMENT_NAME}")
    if not dest_dir.exists():
        dest_dir.mkdir(parents=True)
    plot_losses(train_losses, test_losses, dest_dir / "loss.png")

    x, y_true = next(iter(test_dataloader))
    y_pred = model(x.to(device))
    y_true = y_true[0,0].int().cpu()
    y_pred = y_pred[0,0].detach().cpu()
    plot_prediction_and_target(y_pred, y_true, dest_dir / "prediction.png")

    # TODO: print some metrics of the model
    # ...

# TODO : save model
# ...
