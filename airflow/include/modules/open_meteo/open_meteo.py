from modules.open_meteo.base import OpenMeteoModule


class ChapecoWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_chapeco_weaher_dag"
    latitude: float = -27.1004
    longitude: float = -52.6152


class ErechimWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_erechim_weaher_dag"
    latitude: float = -27.6347
    longitude: float = -52.2730


class CerroLargoWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_cerro_largo_weaher_dag"
    latitude: float = -28.1460
    longitude: float = -54.7380


class PassoFundoWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_passo_fundo_weaher_dag"
    latitude: float = -28.2588
    longitude: float = -52.4091


class RealezaWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_realeza_weaher_dag"
    latitude: float = -25.7680
    longitude: float = -53.5260


class LaranjeirasDOSulWeather(OpenMeteoModule):
    dag_name: str = "open_meteo_laranjeiras_do_sul_weaher_dag"
    latitude: float = -25.4077
    longitude: float = -52.4169
