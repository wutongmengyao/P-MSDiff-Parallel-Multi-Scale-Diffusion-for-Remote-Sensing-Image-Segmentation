# Dataset acquisition and validation

The benchmark images are third-party research datasets and are not covered by
this repository's BSD license. Obtain them from the providers and comply with
their terms. No paper result uses a private dataset.

## UAVid

- Official site: <https://uavid.nl/>
- Paper split: 200 train, 70 validation, 150 test images
- Classes: clutter/background, building, road, tree, low vegetation, moving
  car, static car, human

Extract the release so that the tree begins as follows:

```text
data/UAVid/
├── uavid_train/
│   └── seq1/
│       ├── Images/000000.png ...
│       └── Labels/000000.png ...
├── uavid_val/
│   └── seq16/
│       ├── Images/000000.png ...
│       └── Labels/000000.png ...
└── uavid_test/
    └── seq21/
        └── Images/000000.png ...
```

UAVid test labels are withheld by the provider. `test.py --dataset uavid`
therefore evaluates the labeled validation split. Use the official server for
the test-set result reported in the paper.

## Vaihingen Buildings

- Preprocessed benchmark link used by the baseline:
  <https://drive.google.com/open?id=1nenpWH4BdplSiHdfXs0oYfiA5qL42plB>
- Original ISPRS benchmark information:
  <https://www.isprs.org/education/benchmarks/UrbanSemLab/2d-sem-label-vaihingen.aspx>
- Paper split: files 001–100 train; files 101–168 test
- Task: building versus background

Expected layout:

```text
data/Vaihingen_buildings/
├── building_001.png ... building_168.png
├── building_mask_001.png ... building_mask_168.png
├── building_gt_001.png ...
└── all_buildings_mask_001.png ...
```

Only `building_*.png` and `building_mask_*.png` are consumed by the loader.

## Validate before training

```bash
python scripts/check_data.py --data-root data --dataset all
python scripts/check_data.py --data-root /mnt/datasets --dataset uavid
python scripts/check_data.py --data-root /mnt/datasets --dataset vaihingen
```

The command exits nonzero when a required directory, label, or expected count
is missing. You may keep the datasets elsewhere and pass that parent directory
to every training/evaluation command with `--data_root`.

