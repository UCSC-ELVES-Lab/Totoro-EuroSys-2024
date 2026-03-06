#!/usr/bin/python
import os
import datetime, time
import numpy as np
import pandas as pd
import sys
from sklearn.model_selection import train_test_split
import texthero as hero
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset
from gensim.models import KeyedVectors
import warnings
warnings.filterwarnings("ignore")


class MLPModel(nn.Module):
    def __init__(self, input_dim=35, num_classes=35):
        super(MLPModel, self).__init__()
        self.fc1 = nn.Linear(input_dim, 60)
        self.fc2 = nn.Linear(60, 20)
        self.fc3 = nn.Linear(20, num_classes)
        self.relu = nn.ReLU()
    
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.relu(self.fc2(x))
        x = self.fc3(x)
        return x


def create_model():
    model = MLPModel(input_dim=35, num_classes=35)
    return model


def train_model(model, data, device):
    X = data.loc[:, "col_1":"col_35"]
    y = data["LABEL"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, shuffle=False)

    X_train_t = torch.FloatTensor(X_train.values).to(device)
    y_train_t = torch.LongTensor(y_train.values).to(device)
    X_test_t = torch.FloatTensor(X_test.values).to(device)
    y_test_t = torch.LongTensor(y_test.values).to(device)

    train_size = int(0.9 * len(X_train_t))
    train_dataset = TensorDataset(X_train_t[:train_size], y_train_t[:train_size])
    val_dataset = TensorDataset(X_train_t[train_size:], y_train_t[train_size:])
    
    train_loader = DataLoader(train_dataset, batch_size=100, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=100, shuffle=False)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters())

    train_start_time = time.time()
    print("Training started at: ", str(datetime.datetime.now()))
    
    for epoch in range(100):
        model.train()
        train_loss = 0.0
        for batch_X, batch_y in train_loader:
            optimizer.zero_grad()
            outputs = model(batch_X)
            loss = criterion(outputs, batch_y)
            loss.backward()
            optimizer.step()
            train_loss += loss.item()
        
        model.eval()
        val_loss = 0.0
        correct = 0
        total = 0
        with torch.no_grad():
            for batch_X, batch_y in val_loader:
                outputs = model(batch_X)
                val_loss += criterion(outputs, batch_y).item()
                _, predicted = torch.max(outputs, 1)
                total += batch_y.size(0)
                correct += (predicted == batch_y).sum().item()
        
        val_acc = correct / total if total > 0 else 0
        print(f"Epoch {epoch+1}/100 - loss: {train_loss/len(train_loader):.4f} - val_loss: {val_loss/max(len(val_loader),1):.4f} - val_accuracy: {val_acc:.4f}")
    
    print("Training completed at: ", str(datetime.datetime.now()))
    train_end_time = time.time()
    print("Time taken to train: ", (train_end_time-train_start_time))
    
    print("\nModel evaluation on Test set:")
    model.eval()
    with torch.no_grad():
        outputs = model(X_test_t)
        test_loss = criterion(outputs, y_test_t).item()
        _, predicted = torch.max(outputs, 1)
        accuracy = (predicted == y_test_t).sum().item() / len(y_test_t)
    print(f"Test Loss: {test_loss:.4f}, Test Accuracy: {accuracy:.4f}")
    
    return model


if __name__ == "__main__":
    # path = "/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon"
    path = "/home/chirag/fl/MLP/FederatedML_speech"

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

    init_model = create_model().to(device)

    print("1. Init Model Loaded")

    data = pd.read_csv(path+"/data_test.csv")
    
    new_model = train_model(init_model, data, device)
    
    print("6. Model Trained")
    
    print("7. Model Saved")