import numpy as np
import pandas as pd
import pytest

from src.analisis import filtrar, recta_minimos_cuadrados, resumen_por_grupo, zscore


@pytest.fixture
def df_mini():
    return pd.DataFrame(
        {
            "grupo": ["a", "a", "b", "b"],
            "valor": [10.0, 20.0, 30.0, 40.0],
        }
    )


def test_filtrar_deja_solo_los_mayores(df_mini):
    resultado = filtrar(df_mini, "valor", 20)

    assert len(resultado) == 2
    assert resultado["valor"].min() > 20


def test_resumen_por_grupo_calcula_media(df_mini):
    resultado = resumen_por_grupo(df_mini, "grupo", ["valor"])

    assert resultado.loc["a", ("valor", "mean")] == pytest.approx(15.0)


def test_zscore_tiene_media_cero_y_desviacion_uno(df_mini):
    matriz = df_mini[["valor"]].to_numpy()

    resultado = zscore(matriz)

    np.testing.assert_allclose(resultado.mean(axis=0), [0.0])
    np.testing.assert_allclose(resultado.std(axis=0), [1.0])


def test_recta_minimos_cuadrados_calcula_pendiente_e_intercepto():
    a, b = recta_minimos_cuadrados([1, 2, 3], [3, 5, 7])

    assert a == pytest.approx(2.0)
    assert b == pytest.approx(1.0)