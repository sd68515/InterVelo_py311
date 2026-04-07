import scvelo as scv
import numpy as np
import random
import torch
import scanpy as sc
from scvelo.preprocessing.moments import get_moments
import pandas as pd
from pathlib import Path

from InterVelo.train import train, Constants
from InterVelo._utils import update_dict, autoset_coeff_s
from InterVelo.data import preprocess_data

SEED = 12
torch.manual_seed(SEED)
np.random.seed(SEED)
torch.backends.cudnn.deterministic = True
torch.backends.cudnn.benchmark = False
adata = sc.read_h5ad(Path(__file__).with_name("greenleaf_multivelo_0525.h5ad"))
#data from https://multivelo.readthedocs.io/en/latest/MultiVelo_Fig6.html has been smoothed, the detailed preprocessing steps please refer to MultiVelo tutorial
scv.pp.filter_and_normalize(adata, min_shared_counts=20)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=min(2000, adata.n_vars), subset=True)
#scv.pp.moments(adata, n_pcs=30, n_neighbors=30) ##30
sc.pp.pca(adata)
sc.pp.neighbors(adata, n_pcs=30, n_neighbors=30)
adata = preprocess_data(adata, layers=["Ms","Mu","Mc"], filter_on_r2=False)
spliced = torch.tensor(adata.layers["Ms"])
unspliced = torch.tensor(adata.layers["Mu"])
atac = torch.tensor(adata.layers["Mc"].todense())
inputdata=torch.cat([spliced,unspliced,atac],dim=1)

configs = {
        "name": "InterVelo_multiomics", # 实验名；会体现在 saved/models/<name>/<run_id>/ 和 saved/log/<name>/<run_id>/ 中
        "n_gpu": 1,
        "loss_pearson": {"coeff_s": autoset_coeff_s(adata)} ,# Automatic setting of the spliced correlation objective
        "arch": {"args": {"n_latent": 20,
                          "pred_unspliced": False}},
        "trainer": {
                "epochs": 100,
                "tensorboard": False,
                "save_dir": "saved/example_multiomics/",  # 示例里用相对路径，便于本地直接运行；批量任务/服务器脚本建议改成绝对路径，如 /path/to/output/sample1/saved
                # 注意：InterVelo 会在该目录下继续创建 models/<name>/<run_id>/ 与 log/<name>/<run_id>/，不是直接平铺写文件
        },
    }
configs = update_dict(Constants.default_configs, configs)
trainer = train(adata, inputdata, configs)
