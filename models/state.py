#!/usr/bin/python3
""" State Module for HBNB project """
import models
from models.base_model import BaseModel


class State(BaseModel):
    """ State class """
    name = ""

    @property
    def cities(self):
        """Returns the list of City instances with state_id == State.id."""
        from models.city import City
        city_list = []
        for city in models.storage.all(City).values():
            if city.state_id == self.id:
                city_list.append(city)
        return city_list
