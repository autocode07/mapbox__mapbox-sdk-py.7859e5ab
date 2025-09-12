# mapbox

import os

import requests
from uritemplate import URITemplate


__version__ = "0.1.0"


class Service:
    """Base service class"""

    def get_session(self, token=None, env=None):
        """TODO: Implement this function"""
        session = requests.Session()
    
        if token:
            # Mapbox API uses access_token as a query parameter
            session.params = {'access_token': token}
    
        # Set a user agent to identify the client
        session.headers.update({
            'User-Agent': f'mapbox-python/{__version__}'
        })
    
        return session


class Geocoder(Service):
    """A very simple Geocoding API proxy"""

    def __init__(self, name='mapbox.places', access_token=None):
        """TODO: Implement this function"""
        self.name = name
        self.access_token = access_token
        self.baseuri = 'https://api.mapbox.com/geocoding/v5'
        self.session = self.get_session(token=access_token)

    def forward(self, address, params=None):
        """A forward geocoding request

        See: https://www.mapbox.com/developers/api/geocoding/#forward"""
        uri = URITemplate('%s/{dataset}/{query}.json' % self.baseuri).expand(
            dataset=self.name, query=address)
        return self.session.get(uri, params=params)

    def reverse(self, lon, lat, params=None):
        """A reverse geocoding request

        See: https://www.mapbox.com/developers/api/geocoding/#reverse"""
        uri = URITemplate(self.baseuri + '/{dataset}/{lon},{lat}.json').expand(
            dataset=self.name, lon=str(lon), lat=str(lat))
        return self.session.get(uri, params=params)
