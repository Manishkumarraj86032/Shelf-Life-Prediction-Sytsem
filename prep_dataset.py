import os
import shutil
import random
from pathlib import Path

# Paths
source_dir_1 = Path("dataset/obj (1)/obj")
source_dir_2 = Path("dataset/test/test")
target_dir = Path("dataset_yolo")

# Create target directories
dirs_to_create = [
    target_dir / "images" / "train",
    target_dir / "images" / "val",
    target_dir / "labels" / "train",
    target_dir / "labels" / "val",
]

for d in dirs_to_create:
    d.mkdir(parents=True, exist_ok=True)

# Get all image files
image_files = list(source_dir_1.glob("*.jpg")) + list(source_dir_2.glob("*.jpg"))
# Also look for .jpeg or .png just in case
image_files.extend(list(source_dir_1.glob("*.jpeg")) + list(source_dir_2.glob("*.jpeg")))
image_files.extend(list(source_dir_1.glob("*.png")) + list(source_dir_2.glob("*.png")))

# Filter images that have corresponding label files
valid_pairs = []
for img_path in image_files:
    label_path = img_path.with_suffix(".txt")
    if label_path.exists():
        valid_pairs.append((img_path, label_path))

print(f"Found {len(valid_pairs)} valid image-label pairs.")

# Shuffle and split
random.seed(42)
random.shuffle(valid_pairs)

split_idx = int(len(valid_pairs) * 0.8)
train_pairs = valid_pairs[:split_idx]
val_pairs = valid_pairs[split_idx:]

print(f"Splitting into {len(train_pairs)} training and {len(val_pairs)} validation pairs.")

def copy_pairs(pairs, split_name):
    for img_path, label_path in pairs:
        shutil.copy2(img_path, target_dir / "images" / split_name / img_path.name)
        shutil.copy2(label_path, target_dir / "labels" / split_name / label_path.name)

copy_pairs(train_pairs, "train")
copy_pairs(val_pairs, "val")

print("Dataset preparation complete!")
