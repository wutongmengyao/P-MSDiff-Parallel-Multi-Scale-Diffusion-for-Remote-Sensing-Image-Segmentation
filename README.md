

```

- Download data
    - [Vaihingen Buildings](https://drive.google.com/open?id=1nenpWH4BdplSiHdfXs0oYfiA5qL42plB)
    - [UAVid](https://uavid.nl)



### Train

To train a model use ```train.py```, for example:

```bash
python train.py --dataset vaihingen --scale_procedure loop --n_scales 3 --n_timesteps 25
python train.py --dataset uavid --scale_procedure loop --n_scales 3 --n_timesteps 64

python train.py --dataset uavid --scale_procedure linear --n_scales 3 --n_timesteps 64

python train.py --dataset uavid --scale_procedure linear --n_scales 3 --n_timesteps 4

```

```
