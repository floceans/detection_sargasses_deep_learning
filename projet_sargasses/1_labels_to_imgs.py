"""This script converts all the json labels to npz masks.
The masks are the same size as the associated satellite images."""

# TODO: complete the sargasse/shoal.py module then execute this script

import json
from pathlib import Path

from tqdm import tqdm

from sargasses.settings import ALGAE_MASK_PATH, LABELS_PATH
from sargasses.shoal import SargassumMap


def parse_json_and_save_masks(json_file: Path, dest_dir: Path):
    """Parse a JSON file and save the masks of the sargassum."""
    with open(json_file, "r") as fp:
        labels_dict = json.load(fp)["_via_img_metadata"]

    if "debue" in file.name:
        suffix = "dm"
    elif "barbier" in file.name:
        suffix = "bs"
    elif "guinaldo" in file.name:
        suffix = "gt"
    elif "warren1" in file.name:
        suffix = "w1"
    else:
        suffix = "w2"

    for dico in tqdm(labels_dict.values()):
        smap = SargassumMap.from_dict(dico)
        smap.compute_and_save_mask(suffix, dest_dir)


if __name__ == "__main__":
    if not ALGAE_MASK_PATH.exists():
        ALGAE_MASK_PATH.mkdir()

    json_files = sorted(list(LABELS_PATH.glob("*.json")))
    print("Available JSON files : ", json_files)

    for file in json_files:
        parse_json_and_save_masks(file, ALGAE_MASK_PATH)

    num_masks = len(list(ALGAE_MASK_PATH.glob("*.npz")))
    print(f"--> {num_masks} masks saved in {ALGAE_MASK_PATH}")
