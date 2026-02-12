from typing import Literal, Tuple

import matplotlib.pyplot as plt
import torch
from tqdm import tqdm
import numpy as np

from sargasses.settings import (
    DATASET_PATH,
    PLOTS_PATH,
)

if not DATASET_PATH.exists():
    DATASET_PATH.mkdir()

class SargassesDataset(torch.utils.data.Dataset):
    def __init__(
        self,
        split: Literal["train", "test"] = "train",
        pct_in_train: float = 0.8,
    ):
        """
        Initialisation of torch SargassesDataset:
            - split determines if it's a train or test dataset
            - pct_in_train is used to construct different dataset sizes
        """
        self.split = split
        self.pct_in_train = pct_in_train

        all_crops_files = sorted(list(DATASET_PATH.glob("*.npz")))
        print(f"{len(all_crops_files)} crop files available in {DATASET_PATH}")

        # TODO: define the list of crop paths for the training or test dataset
        self.paths_crops = []
        # ...

        print(f"{len(self.paths_crops)} crop files selected for {split} split")

    def __len__(self) -> int:
        # TODO: return the number of crops in the dataset
        return ...

    def __getitem__(self, idx: int) -> Tuple[torch.Tensor, torch.Tensor]:
        # TODO: load the x and y for the given index sample
        # using the "idx" element of the self.paths_crops list
        # ...
        return torch.Tensor(x), torch.Tensor(y)

    def plot_xy(
        self, x: torch.Tensor, y: torch.Tensor, title: str = "", save=True
    ) -> None:
        _, axs = plt.subplots(1, 2, figsize=(15, 7))
        axs[0].imshow(torch.moveaxis(x, 0, -1).int())
        axs[0].set_title("OTCI")
        axs[1].imshow(torch.moveaxis(y, 0, -1).int())
        axs[1].set_title("Label Mask")
        plt.suptitle(title)
        plt.tight_layout()
        if save:
            plt.savefig(PLOTS_PATH / f"dataset_{title}.png")
        else:
            plt.show()


if __name__ == "__main__":
    # TODO: execute the script to test your dataset

    # Create dataset and plot some samples
    dataset = SargassesDataset("train")
    for i in tqdm([10, 20, 25]):
        x, y = dataset[i]
        print('x.shape : ', x.shape)
        print('y.shape : ', y.shape)
        dataset.plot_xy(x, y, f"Sample_index_{i}")
        print(f"Plot of sample {i} saved in {PLOTS_PATH}")
    print("Done !")
