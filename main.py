from scipy import stats
import pandas as pd
import matplotlib.pyplot as plt


def detect_outliers(df, column):
    df = df.copy()
    df[column] = pd.to_numeric(df[column], errors='coerce')
    df = df.dropna(subset=[column])

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    return df[(df[column] < lower_bound) | (df[column] > upper_bound)]

def load_data(file_path):    
    return pd.read_csv(file_path)

def check_missing(df):
    return df.isnull().sum()

def check_ranges(df):
    issues = {}
    if (df["temperature"] < 0).any():
        issues["temperature"] = "Below expected range"
    return issues

def generate_report(df, missing, anomalies):
    report = f"""
    Data Quality Report
    -------------------
    Missing Values: {missing.sum()}
    Anomalies Detected: {len(anomalies)}
    """
    return report



def plot_data(df):
    plt.plot(df["timestamp"], df["temperature"])
    plt.show()
    



    


class DataApp():
    df = load_data("data/sample_data.csv")

    missing = check_missing(df)
    anomalies = detect_outliers(df, "temperature")

    print(generate_report(df, missing, anomalies))

     
        
if __name__ == '__main__':
    DataApp()