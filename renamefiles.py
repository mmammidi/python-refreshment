import os
import pandas as pd

folderpath = "C:\\test"

def renamefiles():
    for filename in os.listdir(folderpath):
        if filename.endswith("txt"):
            oldpath = os.path.join(folderpath,filename)
            newname = filename.replace("test","test_test")
            newpath = os.path.join(folderpath,newname)
            os.rename(oldpath, newpath)


def cleancsvfiles():
    df = pd.read_csv(folderpath + "\\data.csv")
    df.dropna(inplace=True)
    df.columns = [col.strip().lower() for col in df.columns]
    df.to_csv("C:\\test\\cleaned_data.csv",index=False)

cleancsvfiles()
#renamefiles()

