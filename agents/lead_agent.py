import pandas as pd


def get_companies():

    df = pd.read_csv("data/companies.csv")

    companies = df["Company"].tolist()

    return companies