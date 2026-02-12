"""This script plots a satellite image and its associated mask and
prints the json labels."""

# TODO: execute this script to see what the data looks like

import matplotlib.pyplot as plt
from PIL import Image
from pathlib import Path
import numpy as np
import json


def plot_otci(path: Path):
    """Plots an OTCI image."""
    otci = Image.open(path)
    plt.imshow(otci)
    plt.savefig("otci.png")


def plot_mask(path: Path):
    """Plots an algae mask."""
    label = np.load(path)["arr_0"]
    plt.imshow(label)
    plt.savefig("label.png")


def plot_otci_and_mask(otci_path: Path, mask_path: Path):
    """Plots an OTCI image and its corresponding algae mask."""
    otci = np.asarray(Image.open(otci_path))
    mask = np.load(mask_path)["arr_0"]
    plt.figure(figsize=(10, 8))
    plt.imshow(otci)
    plt.imshow(mask, cmap="cool", alpha=0.5)
    plt.tight_layout()
    plt.savefig("label_mask.png")


if __name__ == "__main__":
    folder = Path("projet_sargasses/data_samples/")
    otci_path = folder / "20210104S3_OTCI.png"
    mask_path = folder / "20210104_w2.npz"

    plot_otci(otci_path)

    plot_mask(mask_path)

    plot_otci_and_mask(otci_path, mask_path)

    # print content of labels.json
    path_json_label = folder / "labels.json"
    with open(path_json_label, "r") as fp:
        labels_dict = json.load(fp)
        for key, value in labels_dict.items():
            print(key, value)

    print("Done !")
