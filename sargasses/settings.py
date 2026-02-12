from pathlib import Path

SARGASSES_PATH = Path("/scratch/shared/sargasses")

# Path to json files
LABELS_PATH = SARGASSES_PATH / "labels"

# Path to OTCI satellite images
OTCI_PATH = SARGASSES_PATH / "png"

# Path to algae masks as npz files
ALGAE_MASK_PATH = SARGASSES_PATH / "masks"

# Path to the dataset samples
DATASET_PATH = SARGASSES_PATH / "dataset"

# Where to save the runs and data of trained models
RUNS_PATH = SARGASSES_PATH / "runs"

PLOTS_PATH = SARGASSES_PATH / "plot_samples"
CROPS_FILE = SARGASSES_PATH / "crops_for_dataset.csv" # RM

SHAPE_IMGS = (4091, 4865)
FULL_DOMAIN = (0, SHAPE_IMGS[0], 0, SHAPE_IMGS[1])

CROP_SIZE = (256, 256)
NUM_CROPS_PER_MASK = ... # TODO: define how many crops to make with one image