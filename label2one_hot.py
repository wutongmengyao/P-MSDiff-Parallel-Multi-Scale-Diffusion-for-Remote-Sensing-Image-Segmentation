import os

import numpy as np
from PIL import Image

label_list = os.listdir('消融实验/结果/label/')
plattern = [0, 0, 0,
            255, 255, 255]
for i in label_list:
    label = Image.open('消融实验/结果/label/' + i).convert('P')
    label = np.array(label)
    # label = label / 255
    label = Image.fromarray(label).convert('P')
    label.putpalette(plattern)
    label.save('消融实验/结果/label/' + i)
