from datetime import datetime
from pathlib import Path
from typing import Tuple, Union
import random

import matplotlib.pyplot as plt
import numpy as np
import torch
import torchvision.transforms.functional as TF
from PIL import Image

from sargasses.settings import (
    ALGAE_MASK_PATH,
    DATASET_PATH,
    OTCI_PATH,
    PLOTS_PATH,
    SHAPE_IMGS,
    CROP_SIZE
)

if not DATASET_PATH.exists():
    DATASET_PATH.mkdir()

class Sample:
    def __init__(self, path_algae_mask: Path) -> None:
        self.path_algae_mask = path_algae_mask
        self.date_str = path_algae_mask.name[:8]
        self.date = datetime.strptime(self.date_str, "%Y%m%d")
        self.annotator = path_algae_mask.name.split("_")[1][:2]

    @property
    def label_mask(self) -> np.ndarray:
        # TODO: load the right label mask
        return ...

    @property
    def otci(self) -> np.ndarray:
        # TODO: find the right OTCI image
        filepath = ...

        with Image.open(filepath) as img:
            arr = np.asarray(img)[:, :, :3]

        # Reshape images that are smaller
        res = np.zeros((SHAPE_IMGS[0], SHAPE_IMGS[1], 3))
        res[: arr.shape[0], : arr.shape[1], :] = arr
        return res

    def plot(
        self, crop: Union[Tuple[int], None] = None, save=True, title: str = ""
    ) -> None:
        _, axs = plt.subplots(1, 2, figsize=(15, 7))
        if crop is not None:
            otci = self.otci[crop[0] : crop[1], crop[2] : crop[3]]
            label = self.label_mask[crop[0] : crop[1], crop[2] : crop[3]]
        else:
            otci, label = self.otci, self.label_mask
        axs[0].imshow(otci.astype(int))
        axs[0].set_title("OTCI")
        axs[1].imshow(label)
        axs[1].set_title("Label Mask")
        plt.suptitle(self.date)
        plt.tight_layout()
        if save:
            if not PLOTS_PATH.exists():
                PLOTS_PATH.mkdir()
            plt.savefig(PLOTS_PATH / f"{self.date_str}_{self.annotator}_{title}.png")
        else:
            plt.show()
        plt.close()

    @property
    def input_img(self) -> torch.Tensor:
        # We use "copy" because of warning :
        # The given NumPy array is not writable, and
        # PyTorch does not support non-writable tensors
        x = torch.from_numpy(np.copy(self.otci)).float()
        x = torch.moveaxis(x, 2, 0)
        return x

    @property
    def target_img(self) -> torch.Tensor:
        # We use "copy" because of warning :
        # The given NumPy array is not writable, and
        # PyTorch does not support non-writable tensors
        y = torch.from_numpy(np.copy(self.label_mask)).float()
        y = torch.unsqueeze(y, 0)
        return y


    def get_cropped_xy(self, top: int, left: int) -> Tuple[torch.Tensor, torch.Tensor]:
        # TODO: crop the x and y to desired size, using TF.crop function
        # Return the tensors for x and y cropped with top-left coordinates
        cropped_x = TF.crop(...).float()
        cropped_y = TF.crop(...).float()
        return cropped_x, cropped_y

    def choose_crop_corner(self) -> Tuple[int, int, int]:
        """Returns the coordinates of the top left corner of the crop
        and its percentage of positive pixels in the target image"""
        # TODO: find a smart way to define the top left corner of a crop
        # ...
        left = ...
        top = ...

        # Crop the image
        cropped_y = TF.crop(...)

        # Calculate the percentage of positive pixels in the cropped image
        perc = ...
        return top, left, perc

    def save_crop(self, top: int, left: int) -> None:
        cropped_x, cropped_y = self.get_cropped_xy(top, left)
        x, y = cropped_x.numpy(), cropped_y.numpy()
        arr = np.concatenate([x, y])
        filename = f"{self.path_algae_mask.stem}_{top}_{left}.npz"
        # TODO: save the cropped x and y in a file
        # Use np.savez_compressed to save the small images on disk
        # in the DATASET_PATH folder
        # ...

if __name__ == "__main__":
    # TODO: execute the following code to test the Sample class

    path_label = ALGAE_MASK_PATH / "20210104_bs.npz"
    sample = Sample(path_label)

    # Plot whole sample
    sample.plot(save=True, title="Whole_sample")


    top, left, perc = sample.choose_crop_corner()
    print('Top-left corner chosen : ', top, left)
    print("Percentage of positive pixels : ", perc)

    # Plot crop
    sample.plot((top, top + 256, left, left + 256), save=True, title="Crop")

    cropped_x, cropped_y = sample.get_cropped_xy(top, left)
    print("Tensor sizes : ", cropped_x.shape, cropped_y.shape)