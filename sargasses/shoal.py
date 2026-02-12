from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List, Tuple

import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from sargasses.settings import OTCI_PATH, SHAPE_IMGS

COLOR: Tuple[int] = (1, 1, 1)  # Color of the line to fill the images
THICKNESS: int = ...  # TODO: Thickness of the line

# TODO : fill all the TODOs of this file.
# Then, execute this file to check that everything works (see end of file)


@dataclass
class Shoal(ABC):
    """Abstract class for a shoal of sargassum."""

    @abstractmethod
    def draw_mask(self, img: np.ndarray):
        """Draw the mask of the shoal on the image.
        Must be implemented in the subclasses."""
        pass

    def plot_mask(self):
        """Plot the mask of the shoal."""
        img = np.zeros((SHAPE_IMGS[0], SHAPE_IMGS[1], 3), np.uint8)
        img = self.draw_mask(img)
        plt.imshow(img)
        plt.savefig("shoal_mask.png")


@dataclass
class ShoalLine(Shoal):
    """Class for a shoal of sargassum represented by a line."""

    list_x: List[int]
    list_y: List[int]

    def draw_mask(self, img: np.ndarray):
        # TODO: draw the line on the image with cv2.polylines
        # see documentation : https://www.geeksforgeeks.org/python/python-opencv-cv2-polylines-method/
        points = [(..., ...) for i in range(...)]
        points = np.array(points, np.int32).reshape((-1, 1, 2))
        img = cv2.polylines(img, [points], False, ..., ...)
        return img


@dataclass
class ShoalPolygon(Shoal):
    """Class for a shoal of sargassum represented by a polygon."""

    list_x: List[int]
    list_y: List[int]

    def draw_mask(self, img: np.ndarray):
        # TODO: draw the line on the image with cv2.fillPoly
        points = ...
        points = np.array(points, np.int32).reshape((-1, 1, 2))
        img = cv2.fillPoly(...)
        return img


@dataclass
class ShoalEllipse(Shoal):
    """Class for a shoal of sargassum represented by an ellipse."""

    cx: int
    cy: int
    rx: int
    ry: int
    theta: int

    def draw_mask(self, img: np.ndarray):
        # TODO: draw the line on the image with cv2.ellipse
        return cv2.ellipse(
            ...
        )


@dataclass
class SargassumMap:
    """Class for a map of multiple sargassum shoals."""
    date: datetime
    otci_path: Path
    shoals: List[Shoal]

    @staticmethod
    def is_dict_valid(json_dict: dict) -> bool:
        """Check if a Region dictionary is valid."""
        attr = json_dict["region_attributes"]
        if len(list(attr.keys())) != 1:
            return False
        key = list(attr.keys())[0]
        if key not in ["object", "objet", "objet "]:
            return False
        if attr[key] not in ["sargasse", "sargasse:"]:
            return False
        return True

    @classmethod
    def from_dict(cls, json_dict: dict) -> "SargassumMap":
        """Create a SargassumMap object from a dictionary."""
        date = datetime.strptime(json_dict["filename"][:8], "%Y%m%d")
        shoals = []

        for dico in json_dict["regions"]:

            # Remove bad labels
            attr = dico["region_attributes"]
            error_str = f"WARNING: {date} - Bad label: {json_dict['filename']} - {attr}"
            if not cls.is_dict_valid(dico):
                print(error_str)
                continue

            # TODO: call the right class depending on the type of object
            #       to define the shoal variable
            sub_dict = dico["shape_attributes"]
            shape_type = sub_dict["name"]
            if shape_type == ...:
                shoal = ...
            elif shape_type == ...:
                shoal = ...
            elif shape_type == ...:
                shoal = ...
            else:
                raise TypeError(f"Unknow type of object: {shape_type}.")
            shoals.append(shoal)

        return SargassumMap(date, OTCI_PATH / json_dict["filename"], shoals)

    def get_mask(self) -> np.ndarray:
        img = np.zeros((SHAPE_IMGS[0], SHAPE_IMGS[1], 3), np.uint8)
        # TODO: with a loop on the list of shoals, draw the mask on the image
        # ...
        return img[:, :, 0]

    def plot(self, save_path:Path):
        otci = np.asarray(Image.open(self.otci_path))
        mask = self.get_mask()
        mask = np.where(mask == 0, np.nan, mask)
        plt.imshow(otci)
        plt.imshow(mask, cmap="viridis_r", interpolation="none")
        plt.savefig(save_path, dpi=300)

    def compute_and_save_mask(self, suffix: str, save_dir: Path):
        filepath = save_dir / f"{self.date.strftime('%Y%m%d')}_{suffix}.npz"
        if not filepath.exists():
            # TODO: compute the mask and save it in a file with np.savez_compressed
            mask = ...
            ...



if __name__ == "__main__":
    import json

    json_file = Path("projet_sargasses/data_samples/labels.json")
    with open(json_file, "r") as fp:
        labels_dict = json.load(fp)["_via_img_metadata"]

    print("Number of maps : ", len(labels_dict.values()))
    map_dict = list(labels_dict.values())[0]
    print("Number of shoals on first map : ", len(map_dict["regions"]))
    smap = SargassumMap.from_dict(map_dict)
    smap.plot("plot_smap.png")
