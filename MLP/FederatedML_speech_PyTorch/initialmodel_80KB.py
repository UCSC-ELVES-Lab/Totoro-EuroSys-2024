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
        self.fc3 = nn.Linear(20, 20)
        self.fc4 = nn.Linear(20, 20)
        self.fc5 = nn.Linear(20, 20)
        self.fc6 = nn.Linear(20, 20)
        self.fc7 = nn.Linear(20, 20)
        self.fc8 = nn.Linear(20, 20)
        self.fc9 = nn.Linear(20, 20)
        self.fc10 = nn.Linear(20, 20)
        self.fc11 = nn.Linear(20, 1)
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
        x = self.sigmoid(self.fc11(x))
        return x


def create_model(path):
    model = MLPModel(input_dim=50)
    torch.save(model.state_dict(), path+'/init_model_0.h5')


if __name__ == '__main__':
    # path = '/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon'
    path = "/home/ec2-user/FederatedML"
    print("Initial model building starts...")
    create_model(path)
    print("Initial model building ends...")