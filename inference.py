import os

pretrained_path = '/Users/kanghyewon/Project/03_nearbrain/dnf_ai/nnUNet/nnunetv2/nnUNet_results'   # path the models have been extracted to, i.e., it should contain a folder Dataset600_IXI
input_path = '/Users/kanghyewon/Project/03_nearbrain/dnf_ai/nnUNet/nnunetv2/nnUNet_raw/Task777_Aneurysm/imagesTs'         # path to a folder containing data to predict, should contain .nii.gz images
output_path = '/Users/kanghyewon/Project/03_nearbrain/dnf_ai/nnUNet/nnunetv2/nnUNet_preprocessed/Task777_Aneurysm'       # path to a folder to write the results to

models_path = os.path.join(pretrained_path, r"Task777_Aneurysm/nnUNetTrainerNoMirroring__nnUNetPlans__3d_fullres")

cmd = ["nnUNetv2_predict_from_modelfolder",
       '-i', f'"{input_path}"',
       '-o', f'"{output_path}"',
       '-m', f'"{models_path}"',
       '-d', 'cpu',
       ]
cmd = ' '.join(cmd)

print(f"-- running command: \n> {cmd}")
os.system(cmd)


