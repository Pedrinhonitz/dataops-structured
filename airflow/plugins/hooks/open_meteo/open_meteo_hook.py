from airflow.providers.http.hooks.http import HttpHook


class OpenMeteoHook(HttpHook):
    def __init__(self) -> None:
        super().__init__(
            method="GET",
            http_conn_id="open_meteo_weather_api",
        )

    def get_data(self, lat: float, long: float, is_current_weather: bool = True) -> dict:
        response = self.run(
            endpoint="/v1/forecast",
            params={
                "latitude": lat,
                "longitude": long,
                "current_weather": is_current_weather,
            },
        )
        return response.json()
