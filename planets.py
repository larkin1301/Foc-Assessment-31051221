import pandas as pd

class Planets:
    def __init__(self) -> None:
        """
        Loads the data from csv once and stores it locally.
        """
        self._data = pd.read_csv("planets.csv")
    
    def __str__(self) -> str:
        return str(self._data) # test this
    
    def get_data(self, planet: str | None = None) -> pd.DataFrame:
        """
        Gets all data for a specified planet, if no planet is specified, returns all planets.
        If a planet is specified but not in the DataFrame, an empty DataFrame is returned.

        :param planet: str - Name of the planet to return data for, if param is not
                                present, this is auto-populated with 'None'.
        :return: DataFrame - DataFrame containing requested data, or blank if the planet 
                                is not found.
        """
        if planet is None:
            return self._data
        
        return self._data[self._data["planet"] == planet].copy()
        
    def relative_to_earth(self, planet: str | None = None) -> pd.DataFrame:
        """
        Returns data for a specified planet but with units relative to earth.

        :param planet: str - Name of the planet to return data for, if param is not
                                present, this is auto-populated with 'None'.
        :return: DataFrame - DataFrame containing requested data, or blank if the planet 
                                is not found.  
        """
        if planet is None:
            pass
        pass
        # Logic for finding and changing specific planet
