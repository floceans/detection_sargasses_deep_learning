import torch
from torch.utils.data import DataLoader
from torchvision import datasets
from torchvision.transforms import ToTensor
import matplotlib.pyplot as plt


def mnist_dataloader(batch_size: int = 1):
    train_dataset = datasets.MNIST(
        train=True,
        transform=ToTensor(),
        root="/scratch/shared",
        download=True,
    )

    train_dataloader = DataLoader(train_dataset, batch_size)

    # test_dataset = datasets.MNIST(
    #     train=False,
    #     transform=ToTensor(),
    #     root="/scratch/shared",
    #     download=True,
    # )

    # test_dataloader = DataLoader(test_dataset, batch_size)

    return train_dataloader  # , test_dataloader


if __name__ == "__main__":
    train_dataloader = mnist_dataloader(64)

    # Parcourez un batch dans le DataLoader
    for images, labels in train_dataloader:
        sample_images = images[:5]  # Les 5 premières images
        sample_labels = labels[:5]  # Les 5 premières étiquettes
        break  # On prend seulement le premier batch

    # Affichez les images et leurs étiquettes
    fig, axes = plt.subplots(1, 5, figsize=(12, 3))

    for i, ax in enumerate(axes):
        ax.imshow(
            sample_images[i].squeeze(), cmap="gray"
        )  # .squeeze() pour retirer la dimension du canal
        ax.set_title(f"Label: {sample_labels[i].item()}")
        ax.axis("off")

    plt.tight_layout()
    plt.savefig("outputs/mnist_exemple.png")
