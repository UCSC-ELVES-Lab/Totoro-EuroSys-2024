#!/usr/bin/python
import os
import datetime, time
from os import walk
import torch
import torch.nn as nn
from numpy import array, average
from plots import Plot
import numpy as np
import pandas as pd
import texthero as hero
from gensim.models import KeyedVectors
from train import MLPModel
from sklearn.model_selection import train_test_split
import pickle
import warnings
import sys
warnings.filterwarnings("ignore")


def vectorize(sentence, model, dimension=50):
    ans = [0]*dimension
    for word in sentence:
        if word in model:
            ans += model[word]
    return ans


def save_plot_object(plot_object):
	dirname = os.path.dirname(__file__)
	with open(dirname + '/figures/pickle_files/combine_models.pickle', 'wb') as handle:
			pickle.dump(plot_object, handle, protocol=pickle.HIGHEST_PROTOCOL)

def load_plot_object():
	dirname = os.path.dirname(__file__)
	if not os.listdir(dirname + '/figures/pickle_files/'):
		combine_models_plot = Plot()
		save_plot_object(combine_models_plot)
	
	combine_models_plot = None
	with open(dirname + '/figures/pickle_files/combine_models.pickle', 'rb') as handle:
		combine_models_plot = pickle.load(handle)
	return combine_models_plot


def load_all_models(path, device):
	mypath = path + "/Received_Models"
	filenames = next(walk(mypath), (None, None, []))[2]
	all_models = []
	for file in filenames:
		if file[0] != "." and file.endswith('.h5'):
			model = MLPModel(input_dim=35, num_classes=35).to(device)
			model.load_state_dict(torch.load(mypath+"/"+file, map_location=device))
			all_models.append(model)
	return all_models


def combine_models(members, weights, device):
	state_dicts = [m.state_dict() for m in members]
	avg_state_dict = {}
	
	for key in state_dicts[0].keys():
		layer_weights = torch.stack([sd[key].float() for sd in state_dicts])
		weights_tensor = torch.tensor(weights, dtype=torch.float32, device=device).view(-1, *([1] * (layer_weights.dim() - 1)))
		avg_state_dict[key] = (layer_weights * weights_tensor).sum(dim=0)
	
	combined_model = MLPModel(input_dim=35, num_classes=35).to(device)
	combined_model.load_state_dict(avg_state_dict)
	return combined_model


def test_combined_model(combined_model, combined_models_plot, device):
	path = "/home/chirag/fl/MLP/FederatedML_speech"
    
	data = pd.read_csv(path+"/data_test.csv")
	model = KeyedVectors.load_word2vec_format(path+"/glove-50")
	data['clean_content'] = hero.clean(data['CONTENT'])
	data['clean_content'] = data['clean_content'].str.split(' ')
	data['word2vec'] = data['clean_content'].apply(lambda x: vectorize(x, model))
	X_test = np.stack(data[['word2vec']].to_numpy().reshape(-1))
	y_test = np.stack(data[['LABEL']].to_numpy().reshape(-1))

	X_test_t = torch.FloatTensor(X_test).to(device)
	y_test_t = torch.LongTensor(y_test).to(device)

	combined_model.eval()
	criterion = nn.CrossEntropyLoss()
	with torch.no_grad():
		outputs = combined_model(X_test_t)
		loss = criterion(outputs, y_test_t).item()
		_, predicted = torch.max(outputs, 1)
		accuracy = (predicted == y_test_t).sum().item() / len(y_test_t)

	loss = round(loss, 2)
	accuracy = round(accuracy*100, 2)
	print("Combined Model Loss: ", loss)
	print("Combined Model Accuracy: ", accuracy)
	combined_models_plot.add_data_point(accuracy)
	combined_models_plot.plot(plot_name="Combined_models_plot", x_label="Time (s)", y_label="Accuracy")
	

if __name__ == '__main__':
	device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
	combined_models_plot = load_plot_object()
	print("\nModel Combining begins...")
	# path = "/Users/taehwan/Desktop/Research/pastry_amazon/src/rice/tutorial/FederatedML_Amazon"
	# path = "/home/ec2-user/FederatedML"
	path = "/home/chirag/fl/MLP/FederatedML"
	all_models = load_all_models(path, device)
	n_models = len(all_models)
	weights = [1/n_models for i in range(1, n_models+1)]

	combine_start_time = time.time()
	print("Combining started at: ", str(datetime.datetime.now()))
	combined_model = combine_models(all_models, weights, device)
	print("Combining completed at: ", str(datetime.datetime.now()))
	combine_end_time = time.time()
	print("Time taken to combine models: ", (combine_end_time-combine_start_time))

	test_combined_model(combined_model=combined_model, combined_models_plot=combined_models_plot, device=device)

	torch.save(combined_model.state_dict(), path + '/init_model_'+str(sys.argv[1])+'.h5')
	print("Model Combining successfully completes...")
	save_plot_object(combined_models_plot)


	