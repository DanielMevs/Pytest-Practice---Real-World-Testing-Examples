import pandas as pd
import pytest


@pytest.fixture()
def data_columns():
    return ['Index', 'Organization Id', 'Name',
            'Website', 'Country', 'Description',
            'Founded', 'Industry', 'Number of employees'
            ]


def test_columns_have_right_field(data_columns):
    df = pd.read_csv('organizations-100.csv')
    assert list(df.columns) == data_columns
