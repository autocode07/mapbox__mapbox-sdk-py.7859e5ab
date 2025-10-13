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
    
        # Get token from parameter, environment variable, or default env var
        if token is None:
            if env is not None:
                token = os.environ.get(env)
            else:
                token = os.environ.get('MAPBOX_ACCESS_TOKEN')
    
        # Add access token to all requests as a parameter
        if token:
            session.params = {'access_token': token}
    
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
        uri = URITemplate('%s/{dataset}/{query}.json' % self.baseuri).expand(
            dataset=self.name, query=address)
        return self.session.get(uri, params=params)

    def reverse(self, lon, lat, params=None):
        """A reverse geocoding request

        See: https://www.mapbox.com/developers/api/geocoding/#reverse"""
        uri = URITemplate(self.baseuri + '/{dataset}/{lon},{lat}.json').expand(
            dataset=self.name, lon=str(lon), lat=str(lat))
        return self.session.get(uri, params=params)
