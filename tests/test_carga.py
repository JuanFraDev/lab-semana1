import numpy as np
import pandas as pd
import pytest

from src.carga import limpiar


@pytest.fixture
def df_prueba():
    return pd.DataFrame(
        {
            "PassengerId": [1, 1, 2],
            "Name": [" Juan ", " Juan ", "Maria"],
            "Sex": [" MALE ", " MALE ", "FEMALE"],
            "Age": [20.0, 20.0, np.nan],
            "Fare": [10.0, 10.0, 15.0],
            "Cabin": [np.nan, np.nan, np.nan],
        }
    )


def test_limpiar_elimina_duplicados(df_prueba):
    resultado = limpiar(df_prueba)

    assert len(resultado) == 2


def test_limpiar_sin_nulos_numericos(df_prueba):
    resultado = limpiar(df_prueba)

    columnas_numericas = resultado.select_dtypes(include=np.number)

    assert not columnas_numericas.isnull().any().any()
