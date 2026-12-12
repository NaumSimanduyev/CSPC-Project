import pandas as pd 
import pytest 
import sys
import os
import shutil

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, os.path.join(ROOT, "src"))
from analysis import calculate_means, calculate_descriptive,quality_distribution, correlation_all_features,correlated_feature_pairs, group_means_by_quality,count_outliers,multiple_regression,save_results, main
from data_processing import prepare_data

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

def test_calculate_means(sample_data):
    means=calculate_means(sample_data)
    assert len(means)==2
    assert means[0]==pytest.approx(sample_data["quality"].mean())
    assert means[1]==pytest.approx(sample_data["alcohol"].mean())

def test_calculate_descriptive(sample_data):
    result=calculate_descriptive(sample_data)
    assert "id" not in result.index 
    assert "mean" in result.columns
    assert "median" in result.columns 
    assert "std" in result.columns 
    assert "min" in result.columns 
    assert "max" in result.columns 

def test_quality_distribution(sample_data):
    result=quality_distribution(sample_data)
    assert result.empty==0
    assert result.sum()==len(sample_data)

def test_correlation_all_features(sample_data):
    result=correlation_all_features(sample_data) 
    assert "pearson" in result.columns 
    assert "spearman" in result.columns 
    assert "id" not in result.index
    assert "quality" not in result.index  

def test_correlated_feature_pairs(sample_data):
    result=correlated_feature_pairs(sample_data)
    assert isinstance(result,list)
    for i in result: 
        assert len(i)==3
        assert abs(i[2])>=0.5 

def test_group_means_by_quality(sample_data):
    result=group_means_by_quality(sample_data)
    assert result.empty==0
    assert "count" in result.columns 
    assert "low (<=4)" not in result.index
    assert "medium (5-6)" in result.index
    assert "high (>=7)" in result.index 

def test_count_outliers(sample_data):
    count=count_outliers(sample_data) 
    assert isinstance(count,pd.Series) 
    assert count.empty==0
    assert "id" not in count.index
    assert "quality" in count.index 

def test_multiple_regression(sample_data):
    clean_data=sample_data.dropna()
    result=multiple_regression(clean_data)
    assert isinstance(result, tuple)
    assert len(result)==2
    assert isinstance(result[0], pd.Series)
    assert isinstance(result[1], float) 

def test_save_results(sample_data, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)  # never touch the real results folder
    clean_data=sample_data.dropna()
    means=calculate_means(clean_data)
    coefficients,r_squared=multiple_regression(clean_data)

    dict_results={
        "mean_quality":means[0],
        "mean_alcohol":means[1],
        "descriptive":calculate_descriptive(clean_data),
        "distribution":quality_distribution(clean_data),
        "correlations":correlation_all_features(clean_data),
        "pairs":correlated_feature_pairs(clean_data),
        "group_means":group_means_by_quality(clean_data),
        "outliers":count_outliers(clean_data),
        "coefficients":coefficients,
        "r_squared":r_squared
    }

    save_results(clean_data,dict_results)
    assert os.path.exists("results/analysis_results.txt")

def test_main_writes_report_without_duplicates(tmp_path, monkeypatch):
    (tmp_path / "data").mkdir()
    shutil.copy(os.path.join(ROOT, "data", "winequality-data.csv"), tmp_path / "data")
    monkeypatch.chdir(tmp_path)
    main()
    report = (tmp_path / "results" / "analysis_results.txt").read_text(encoding="utf-8")
    assert f"Number of observations: {len(prepare_data())}\n" in report
