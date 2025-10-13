# mapbox

import os

import requests
from uritemplate import URITemplate


__version__ = "0.1.0"


class Service:
    """Base service class"""

    def get_session(self, token=None, env=None):
        access_token = token or (env or os.environ).get('MapboxAccessToken')
        session = requests.Session()
        session.params.update(access_token=access_token)
        return session


class Geocoder(Service):
    """A very simple Geocoding API proxy"""

    def __init__(self, name='mapbox.places', access_token=None):
        self.name = name
        self.baseuri = 'https://api.mapbox.com/v4/geocode'
        self.session = self.get_session(access_token)

    def forward(self, address, params=None):
        """A forward geocoding request

        See: https://www.mapbox.com/developers/api/geocoding/#forward"""
        if params is None:
            params = {}
    
        # Construct the geocoding endpoint URL
        endpoint = f"geocoding/v5/mapbox.places/{address}.json"
    
        # Make the API request using the class's request method
        return self._request('GET', endpoint, params=params)

    def reverse(self, lon, lat, params=None):
        """A reverse geocoding request

        See: https://www.mapbox.com/developers/api/geocoding/#reverse"""
        uri = URITemplate(self.baseuri + '/{dataset}/{lon},{lat}.json').expand(
            dataset=self.name, lon=str(lon), lat=str(lat))
        return self.session.get(uri, params=params)
