from hooks.open_meteo.open_meteo_hook import OpenMeteoHook


class OpenMeteoModule(OpenMeteoHook):
    dag_name: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    is_current_weather: bool = True

    def __init__(self):
        super().__init__()

    def extract(self) -> None:
        data = self.get_data(
            lat=self.latitude,
            long=self.longitude,
            is_current_weather=True,
        )
        print(data)

    def transform(self) -> None:
        print("Not Implemented")

    def load(self) -> None:
        print("Not Implemented")
