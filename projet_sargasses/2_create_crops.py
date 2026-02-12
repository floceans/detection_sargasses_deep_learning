"""This script generates a training dataset of crops of satellite images and masks."""

from pathlib import Path

from joblib import Parallel, delayed
from tqdm import tqdm

from sargasses.sample import Sample
from sargasses.settings import ALGAE_MASK_PATH, NUM_CROPS_PER_MASK, DATASET_PATH

# TODO: first, fill the TODO of the sample.py file, then complete this file.
# Then execute if to generate the training dataset

def generate_crops(path: Path):
    """Generates crop for one sample."""
    sample = Sample(path)
    # TODO: Make a loop to save NUM_CROPS_PER_MASK crops per sample
    # ...


if __name__ == "__main__":

    paths_masks = sorted(list(ALGAE_MASK_PATH.glob("*")))

    # loop on the ~200 big npz masks
    # the loop is parallelized to speed up the process
    crops = Parallel(n_jobs=10)(delayed(generate_crops)(path) for path in tqdm(paths_masks))

    num_samples = len(list(DATASET_PATH.glob("*.npz")))
    print(f"--> {num_samples} samples saved in {DATASET_PATH}")
