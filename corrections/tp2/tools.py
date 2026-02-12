from torch.utils.data import DataLoader, Subset
from torchvision import datasets
from torchvision.transforms import ToTensor
import matplotlib.pyplot as plt
import torch


def visualize_mnist_predictions(model, epoch, sample_size=5):
    """
    Visualise les prédictions d'un modèle PyTorch sur un échantillon constant d'images MNIST.
    """
    # Sélectionner un sous-échantillon constant du jeu de test
    test_dataset = test_dataset = datasets.MNIST(
        train=False,
        transform=ToTensor(),
        root="/scratch/shared",
        download=True,
    )
    indices = range(sample_size)
    test_sample = Subset(test_dataset, indices)
    sample_loader = DataLoader(test_sample, batch_size=sample_size, shuffle=False)
    x_sample, y_sample = next(iter(sample_loader))

    # Mettre le modèle en mode évaluation
    model.eval()
    with torch.no_grad():
        y_pred = model(x_sample)
        y_pred_classes = torch.argmax(y_pred, dim=1)

    # Préparer la figure
    fig, axes = plt.subplots(1, sample_size, figsize=(15, 3))
    fig.suptitle(f"Prédictions après l'époque {epoch}", fontsize=16)

    for i in range(sample_size):
        axes[i].imshow(x_sample[i].cpu().squeeze(), cmap="gray")
        axes[i].axis("off")
        axes[i].set_title(
            f"{y_pred_classes[i].item()} ({y_sample[i].item()})",
            color="green" if y_pred_classes[i] == y_sample[i] else "red",
        )

    plt.savefig(f"outputs/prediction_epoch_{epoch}.png")
