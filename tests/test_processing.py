import pandas as pd 
import pytest 
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))
from data_processing import load_data, clean_duplicateNA, check_ids, check_negative, check_qualityRange

@pytest.fixture
def sample_data():
    df=pd.DataFrame({
        "id":[1,2,3,4,4],
        "fixed.acidity":[7.1,6.8,6.6,8.1,5.3],
        "volatile.acidity":[0.15,0.16,0.16,0.17,0.18],
        "citric.acid":[0.38,0.4,0.25,0.32,0.06],
        "residual.sugar":[0.8,15.1,18,2,1.2],
        "chlorides":[0.05,0.04,0.06,0.03,0.05],
        "free.sulfur.dioxide":[10,20,15,25,12],
        "total.sulfur.dioxide":[30,40,35,50,28],
        "density":[0.99,0.98,0.97,0.99,0.98],
        "pH":[3.2,3.3,3.1,3.4,3.0],
        "sulphates":[0.6,0.5,0.7,None,0.6],
        "alcohol":[9.5,10.2,11.0,9.8,12.0],
        "quality":[5,6,6,8,9]
    })
    return df 

def test_load_data():
    df_realData=load_data()
    assert isinstance(df_realData,pd.DataFrame)
    assert len(df_realData)>0

def test_duplicateNA(sample_data):
    cleaned=clean_duplicateNA(sample_data)
    assert cleaned.isnull().sum().sum()==0
    assert cleaned.duplicated().sum()==0 

def test_check_ids(sample_data):
    assert check_ids(sample_data)==0 

def test_check_negative(sample_data):
    assert check_negative(sample_data)==1 

def test_check_qualityRange(sample_data):
    assert check_qualityRange(sample_data)==1
