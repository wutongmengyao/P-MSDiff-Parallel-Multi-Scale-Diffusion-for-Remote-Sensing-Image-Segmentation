# P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation

Official reproducibility repository for the manuscript **“P-MSDiff: Parallel
Multi-Scale Diffusion for Remote Sensing Image Segmentation.”**

- **Manuscript ID:** arXiv:2405.20443 (version 2, 24 July 2024)
- **Paper:** [arXiv abstract](https://arxiv.org/abs/2405.20443) · [PDF](https://arxiv.org/pdf/2405.20443)
- **License:** BSD 3-Clause; see [`LICENSE`](LICENSE)

## Authors and affiliations

1. Qi Zhang — School of Information Science and Technology, Northwest University, Xi'an, China
2. Guohua Geng — School of Information Science and Technology, Northwest University, Xi'an, China (corresponding author)
3. Longquan Yan — School of Information Science and Technology, Northwest University, Xi'an, China
4. Pengbo Zhou — School of Art and Media, Beijing Normal University, Beijing, China
5. Zhaodi Li — School of Management, Nanjing Police University, Nanjing, China
6. Kang Li — School of Information Science and Technology, Northwest University, Xi'an, China
7. Qinglin Liu — School of Information Science and Technology, Northwest University, Xi'an, China

The public manuscript does not provide a separate journal submission number;
`arXiv:2405.20443` is therefore the public manuscript identifier used here.

## What is included

This repository contains the model, training and evaluation entry points,
dataset loaders, exact experiment launchers, environment specifications,
dataset validation tooling, and the numerical results reported in the paper.
The implementation includes the 1/2-scale parallel diffusion branch and the
Cross-Bridge Linear Attention (CBLA) operation described in Equations 11–14.

The UAVid and Vaihingen image files are not redistributed because their
licenses are controlled by the dataset owners. [`DATASETS.md`](DATASETS.md)
provides the official download locations, the exact split and directory
layout, and a checker that detects missing files before training. This is the
standard reproducible distribution method for these licensed benchmarks.

## Repository map

| Path | Purpose |
| --- | --- |
| `train.py` | Training CLI for UAVid, Vaihingen Buildings, Cityscapes, and Pascal VOC. |
| `test.py` | Checkpoint evaluation CLI; reports IoU/mIoU and F1. |
| `label2one_hot.py` | CLI utility for normalizing binary masks and assigning a black/white indexed palette. |
| `networks/network.py` | P-MSDiff network, time embeddings, CBLA, main encoder-decoder, and 1/2-scale branch. |
| `utils/trainer.py` | Recursive multi-scale denoising loop, AdamW optimization, paper loss, checkpointing, and TensorBoard logging. |
| `utils/evaluation.py` | Inference loop, patch aggregation, loss functions, IoU, per-class IoU, and F1. |
| `utils/uavid_loader.py` | UAVid split discovery, color-to-class conversion, normalization, cropping, and augmentation. |
| `utils/vaihingen_buildings_loader.py` | Fixed 100/68 Vaihingen Buildings split and binary-mask loader. |
| `utils/cityscapes_loader.py` | Optional Cityscapes loader retained from the baseline. |
| `utils/pascal_voc_loader.py` | Optional Pascal VOC loader retained from the baseline. |
| `scripts/check_data.py` | Validates benchmark directory structure and expected sample counts. |
| `scripts/smoke_test.py` | Runs a CPU forward-pass test without downloading a dataset. |
| `scripts/train_uavid.sh` | Exact paper-setting UAVid training command. |
| `scripts/train_vaihingen.sh` | Exact paper-setting Vaihingen training command. |
| `scripts/evaluate.sh` | Evaluation command wrapper for either benchmark. |
| `results/paper_results.csv` | Paper-reported aggregate and per-class results. |
| `requirements.txt` | Pinned Python dependencies. |
| `rnd.yml` | Fully pinned CUDA 11.8 Conda environment inherited from the RNDiff baseline. |
| `DATASETS.md` | Download, licensing, split, layout, and validation instructions. |
| `CITATION.cff` | Machine-readable citation metadata. |

## Environment

The paper experiments used an AMD Ryzen 9 5950X, 64 GB RAM, and one NVIDIA
GeForce RTX 3090. The software reference is Python 3.10, PyTorch 2.0.1,
torchvision 0.15.2, and CUDA 11.8.

```bash
conda env create -f rnd.yml
conda activate rnd
```

Alternatively, in an existing Python 3.10 environment:

```bash
python -m pip install -r requirements.txt
```

Check the installation without any data:

```bash
python scripts/smoke_test.py
```

## Data

Download both benchmarks from their official providers and arrange them under
`data/` as documented in [`DATASETS.md`](DATASETS.md). Then validate them:

```bash
python scripts/check_data.py --data-root data --dataset all
```

Expected paper splits:

| Dataset | Train | Validation | Test/evaluation | Classes |
| --- | ---: | ---: | ---: | ---: |
| UAVid | 200 | 70 | 150 unlabeled test images | 8 |
| Vaihingen Buildings | first 100 patches | — | remaining 68 patches | 2 |

The local UAVid evaluation command uses the labeled validation split because
the official 150-image test labels are withheld. Paper test-set numbers require
submitting generated predictions to the UAVid evaluation server.

## Reproduce the experiments

Both launchers encode the settings in Section IV-A of the paper: 100 epochs,
batch size 4, 128 diffusion steps, 512×512 patches, AdamW, learning rate
`1e-5`, weight decay `0.01`, cosine annealing with a 10-epoch restart, random
horizontal flip and color jitter, and loss
`MSE + 0.2 × CE + 0.8 × Dice`.

```bash
bash scripts/train_vaihingen.sh data
bash scripts/train_uavid.sh data
```

Equivalent direct commands are:

```bash
python train.py --data_root data --dataset vaihingen --epochs 100 --batch_size 4 \
  --learning_rate 1e-5 --weight_decay 0.01 --scale_procedure loop \
  --n_scales 3 --n_timesteps 128 --max_patch_size 512 --seed 0

python train.py --data_root data --dataset uavid --epochs 100 --batch_size 4 \
  --learning_rate 1e-5 --weight_decay 0.01 --scale_procedure loop \
  --n_scales 3 --n_timesteps 128 --max_patch_size 512 --seed 0
```

Evaluate a checkpoint:

```bash
bash scripts/evaluate.sh vaihingen output/checkpoints/RUN/CHECKPOINT.pt data
bash scripts/evaluate.sh uavid output/checkpoints/RUN/CHECKPOINT.pt data
```

Training writes checkpoints to `output/checkpoints/` and TensorBoard logs to
`output/logs/`. Inspect the latter with `tensorboard --logdir output/logs`.

## Paper-reported results

| Dataset | Metric | P-MSDiff |
| --- | --- | ---: |
| Vaihingen Buildings | mIoU | 93.90 |
| Vaihingen Buildings | F1 | 98.93 |
| UAVid test | mIoU | 68.70 |

UAVid per-class IoU is Building 87.0, Road 81.0, Tree 79.4, Low Vegetation
62.9, Moving Car 73.8, Static Car 62.9, Human 31.9, and Clutter 67.3. The
machine-readable table is in [`results/paper_results.csv`](results/paper_results.csv).

## Implementation provenance

The recursive denoising utilities are based on the BSD-3-Clause
[`benediktkol/recursive-noise-diffusion`](https://github.com/benediktkol/recursive-noise-diffusion)
repository at commit `183696b2d26f245a35a019980fca9adc20f0f4ef`.
P-MSDiff adds the paper's CBLA, parallel half-scale branch, composite loss,
and experiment settings. See the source comments for the equation mapping.

## Citation

```bibtex
@misc{zhang2024pmsdiff,
  title         = {P-MSDiff: Parallel Multi-Scale Diffusion for Remote Sensing Image Segmentation},
  author        = {Zhang, Qi and Geng, Guohua and Yan, Longquan and Zhou, Pengbo and Li, Zhaodi and Li, Kang and Liu, Qinglin},
  year          = {2024},
  eprint        = {2405.20443},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  doi           = {10.48550/arXiv.2405.20443}
}
```
