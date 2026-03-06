import os
import torch
import torch.nn as nn
import warnings
warnings.filterwarnings("ignore")
import sys


class MLPModel(nn.Module):
    def __init__(self, input_dim=50):
        super(MLPModel, self).__init__()
        layers = [nn.Linear(input_dim, 60), nn.ReLU()]
        for _ in range(25):
            layers.extend([nn.Linear(20, 20), nn.ReLU()])
        layers[2] = nn.Linear(60, 20)
        layers.append(nn.Linear(20, 1))
        layers.append(nn.Sigmoid())
        self.network = nn.Sequential(*layers)
    
    def forward(self, x):
        return self.network(x)


def create_model(path):
    model = MLPModel(input_dim=50)
    torch.save(model.state_dict(), path+'/init_model_0.h5')


if __name__ == '__main__':
    # path = '/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon'
    path = "/home/ec2-user/FederatedML"
    print("Initial model building starts...")
    create_model(path)
    print("Initial model building ends...")