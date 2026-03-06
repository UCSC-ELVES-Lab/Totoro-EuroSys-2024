import os
import torch
import torch.nn as nn
import warnings
warnings.filterwarnings("ignore")
import sys


class MLPModel(nn.Module):
    def __init__(self, input_dim=50):
        super(MLPModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, 60)
        self.fc2 = nn.Linear(60, 20)
        self.fc3 = nn.Linear(20, 1)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()
    
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.sigmoid(self.fc3(x))
        return x


def create_model(path):
    model = MLPModel(input_dim=50)
    torch.save(model.state_dict(), path+'/init_model_0.h5')


if __name__ == '__main__':
    # path = '/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon'
    path = "/home/chirag/fl/MLP/FederatedML"
    # path = "/home/ec2-user/FederatedML"
    print("Initial model building starts...")
    create_model(path)
    print("Initial model building ends...")