# -*- coding: utf-8 -*-
"""
Created on Sun Oct 26 16:57:58 2025

@author: Carlos Gil
"""

import nibabel as nib
import matplotlib.pyplot as plt
import numpy as np

# Load a NIfTI file

nifti_img = nib.load('sub-01_T1w.nii')

vol= nifti_img.get_fdata()

print(dir(nifti_img))

print(vol.shape)
print(type(vol))

sagital= vol[100,:, :]
coronal= vol[:, 100,:]
axial= vol[:, :, 100]

print(coronal.shape)

plt.imshow(coronal)

plt.show()