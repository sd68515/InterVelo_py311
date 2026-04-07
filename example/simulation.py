import scvelo as scv
import numpy as np
import random
import torch
import scanpy as sc
from scvelo.preprocessing.moments import get_moments

from InterVelo.train import train, Constants
from InterVelo.simulation2 import simulation
from InterVelo._utils import update_dict, autoset_coeff_s
from InterVelo.data import preprocess_data

SEED = 1
torch.manual_seed(SEED)
torch.backends.cudnn.enabled = True
torch.backends.cudnn.benchmark = True
np.random.seed(SEED)
random.seed(SEED)
#multiomic simulated data
alpha = np.random.lognormal(mean=2, sigma=1, size=1000)
alpha_c = np.random.lognormal(mean= -2, sigma=0.5, size=1000)
beta = np.random.lognormal(mean= 0, sigma=0.3, size=1000)
gamma = np.random.lognormal(mean= 0, sigma=0.3, size=1000)
adata = simulation(
        n_obs=10000, n_vars=1000, alpha_c=alpha_c, alpha=alpha, beta=beta, gamma=gamma,
        alpha_=0, t_max=20, noise_model="normal", noise_level=0.8, 
        random_seed=SEED
        )

adata.var["alpha_c"]=alpha_c
adata.var["alpha"]=alpha
adata.var["beta"]=beta
adata.var["gamma"]=gamma
#preprocess data
scv.pp.filter_and_normalize(adata, min_shared_counts=20)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=min(2000, adata.n_vars), subset=True)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30) 
adata.layers["Ma"]=get_moments(adata, layer="atac")
adata = preprocess_data(adata, layers=["Ma","Ms","Mu"], filter_on_r2=False)
#spliced = csr_matrix(adata.layers["spliced"]).astype(np.float32).A
spliced = torch.tensor(adata.layers["Ms"])
unspliced = torch.tensor(adata.layers["Mu"])
inputdata = torch.tensor(adata.layers["Ma"].astype(np.float32))
inputdata=torch.cat([spliced,unspliced,inputdata],dim=1)
#model train  
configs = {
        "name": "InterVelo_simulation", # 实验名；会体现在 saved/models/<name>/<run_id>/ 和 saved/log/<name>/<run_id>/ 中
        "n_gpu": 1,
        "loss_pearson": {"coeff_s": autoset_coeff_s(adata)},# Automatic setting of the spliced correlation objective
        "arch": {"args": {"n_latent": 20}},
        "trainer": {
                "epochs": 100,
                "tensorboard": False,
                "save_dir": "saved/example_simulation/",  # 示例里用相对路径，便于本地直接运行；批量任务/服务器脚本建议改成绝对路径，如 /path/to/output/sample1/saved
                # 注意：InterVelo 会在该目录下继续创建 models/<name>/<run_id>/ 与 log/<name>/<run_id>/，不是直接平铺写文件
        },
    }
configs = update_dict(Constants.default_configs, configs)
trainer = train(adata, inputdata, configs)
