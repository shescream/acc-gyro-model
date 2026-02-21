import torch
import os
import pandas as pd

class CustomLoader(torch.utils.data.Dataset): 
    def __init__(self,path:str,verbose:bool=False):
        """
        path:str = path to data
        trainPercent:int = percentage of data used for training
        trainingData:bool = True if training data is to be loaded, False if test data is to be loaded
        verbose:bool = True if file names and data lengths are to be printed, False otherwise
        """
        self.dic = {chr(i + 65): i for i in range(19)}
        self.revDic = {v: k for k, v in self.dic.items()}
        self.DATAPATH:str = path
        filesInDir = os.listdir(path)
        numOfFiles:int = len(filesInDir)
        self.data = [[] for _ in range(19)]
        for fileName in filesInDir:
            filePath = os.path.join(self.DATAPATH,fileName)
            fileData = pd.read_csv(filePath,header=None)
            fileData[5] = fileData[5].str.rstrip(';').astype(float)
            if (verbose): print(f"file: {fileName} data:{len(fileData)}")
            for i in range(len(fileData)):
                self.data[self.dic[fileData[i][1]]].append(fileData[i][3:6])
    def __len__(self):
        len(self.data)

    def __getitem__(self, idx):
        return self.data[idx]

if __name__ == "__main__":
    pass
#     a = datasetLoader(r"./archive/wisdm-dataset/wisdm-dataset/raw/phone/accel",80,True,False)
#     print(a)