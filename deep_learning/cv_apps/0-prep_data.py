#!/usr/bin/env python3
"""
Download the Pascal VOC 2012 dataset and
organize it into the YOLOv8 format
"""
import shutil
import tarfile
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


CLASSES = ["person", "car", "bicycle"]
ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "datasets" / "detection"

URL = (
    "https://thor.robots.ox.ac.uk/pascal/VOC/voc2012/"
    "VOCtrainval_11-May-2012.tar"
)


def download_dataset():
    """Download and extract the Pascal VOC 2012 dataset."""
    archive = ROOT / "datasets" / "VOCtrainval_11-May-2012.tar"
    voc = ROOT / "datasets" / "VOCdevkit" / "VOC2012"

    archive.parent.mkdir(parents=True, exist_ok=True)

    if not voc.exists():
        if not archive.exists():
            urllib.request.urlretrieve(URL, archive)

        with tarfile.open(archive) as tar:
            tar.extractall(path=archive.parent, filter="data")

    return voc


def convert_annotation(annotation):
    """Convert Pascal VOC annotations to normalized YOLO labels."""
    root = ET.parse(annotation).getroot()

    width = float(root.findtext("size/width"))
    height = float(root.findtext("size/height"))

    labels = []

    for obj in root.findall("object"):
        name = obj.findtext("name")

        if name not in CLASSES:
            continue

        box = obj.find("bndbox")
        xmin = float(box.findtext("xmin"))
        ymin = float(box.findtext("ymin"))
        xmax = float(box.findtext("xmax"))
        ymax = float(box.findtext("ymax"))

        x_center = (xmin + xmax) / (2 * width)
        y_center = (ymin + ymax) / (2 * height)
        box_width = (xmax - xmin) / width
        box_height = (ymax - ymin) / height

        class_id = CLASSES.index(name)

        labels.append(
            f"{class_id} {x_center:.6f} {y_center:.6f} "
            f"{box_width:.6f} {box_height:.6f}"
        )

    return labels


def prepare_split(voc, split):
    """Prepare images and YOLO labels for a dataset split."""
    images = DATASET / "images" / split
    labels = DATASET / "labels" / split

    images.mkdir(parents=True, exist_ok=True)
    labels.mkdir(parents=True, exist_ok=True)

    samples = ROOT / f"{split}_samples.txt"

    if not samples.exists():
        samples = voc / "ImageSets" / "Main" / f"{split}.txt"

    for sample in samples.read_text().splitlines():
        if not sample.strip():
            continue

        name = Path(sample.strip()).stem
        image = voc / "JPEGImages" / f"{name}.jpg"
        annotation = voc / "Annotations" / f"{name}.xml"

        yolo_labels = convert_annotation(annotation)

        shutil.copy2(image, images / image.name)

        content = "\n".join(yolo_labels)
        if content:
            content += "\n"

        (labels / f"{name}.txt").write_text(content)


def create_yaml():
    """Create the YOLO dataset configuration file."""
    content = (
        "path: datasets/detection/\n"
        "train: images/train\n"
        "val: images/val\n\n"
        "nc: 3\n"
        'names: ["person", "car", "bicycle"]\n'
    )

    (DATASET / "data.yaml").write_text(content)


def main():
    """Download and prepare the complete detection dataset."""
    voc = download_dataset()

    for split in ("train", "val"):
        prepare_split(voc, split)

    create_yaml()


if __name__ == "__main__":
    main()
