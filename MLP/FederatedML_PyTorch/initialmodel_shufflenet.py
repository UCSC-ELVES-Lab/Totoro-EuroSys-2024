import os
import torch
import torch.nn as nn
import warnings
warnings.filterwarnings("ignore")
import sys


class MLPModel(nn.Module):
    def __init__(self, input_dim=50):
        super(MLPModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, 64)
        self.fc4 = nn.Linear(64, 64)
        self.fc5 = nn.Linear(64, 64)
        self.fc6 = nn.Linear(64, 64)
        self.fc7 = nn.Linear(64, 64)
        self.fc8 = nn.Linear(64, 64)
        self.fc9 = nn.Linear(64, 64)
        self.fc10 = nn.Linear(64, 64)
        self.fc11 = nn.Linear(64, 64)
        self.fc12 = nn.Linear(64, 20)
        self.fc13 = nn.Linear(20, 20)
        self.fc14 = nn.Linear(20, 20)
        self.fc15 = nn.Linear(20, 20)
        self.fc16 = nn.Linear(20, 20)
        self.fc17 = nn.Linear(20, 20)
        self.fc18 = nn.Linear(20, 20)
        self.fc19 = nn.Linear(20, 20)
        self.fc20 = nn.Linear(20, 20)
        self.fc21 = nn.Linear(20, 20)
        self.fc22 = nn.Linear(20, 20)
        self.fc23 = nn.Linear(20, 20)
        self.fc24 = nn.Linear(20, 20)
        self.fc25 = nn.Linear(20, 10)
        self.relu = nn.ReLU()
        self.sigmoid = nn.Sigmoid()
    
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.relu(self.fc3(x))
        x = self.relu(self.fc4(x))
        x = self.relu(self.fc5(x))
        x = self.relu(self.fc6(x))
        x = self.relu(self.fc7(x))
        x = self.relu(self.fc8(x))
        x = self.relu(self.fc9(x))
        x = self.relu(self.fc10(x))
        x = self.relu(self.fc11(x))
        x = self.relu(self.fc12(x))
        x = self.relu(self.fc13(x))
        x = self.relu(self.fc14(x))
        x = self.relu(self.fc15(x))
        x = self.relu(self.fc16(x))
        x = self.relu(self.fc17(x))
        x = self.relu(self.fc18(x))
        x = self.relu(self.fc19(x))
        x = self.relu(self.fc20(x))
        x = self.relu(self.fc21(x))
        x = self.relu(self.fc22(x))
        x = self.relu(self.fc23(x))
        x = self.relu(self.fc24(x))
        x = self.sigmoid(self.fc25(x))
        return x


def create_model(path):
    model = MLPModel(input_dim=50)
    torch.save(model.state_dict(), path+'/init_model_shuffle.h5')


if __name__ == '__main__':
    # path = '/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon'
    path = "/home/chirag/fl/MLP/FederatedML"
    print("Initial model building starts...")
    create_model(path)
    print("Initial model building ends...")
