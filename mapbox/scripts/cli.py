"""
Main click group for CLI
"""


import logging
from pkg_resources import iter_entry_points
import sys

import click
from click_plugins import with_plugins
import cligj

import mapbox


def configure_logging(verbosity):
    """TODO: Implement this function"""
    # Map verbosity levels to logging levels
    if verbosity >= 2:
        log_level = logging.DEBUG
    elif verbosity == 1:
        log_level = logging.INFO
    elif verbosity == 0:
        log_level = logging.WARNING
    else:  # verbosity < 0 (quiet mode)
        log_level = logging.ERROR
    
    # Configure the root logger
    logging.basicConfig(
        level=log_level,
        format='%(levelname)s: %(message)s',
        stream=sys.stderr
    )


@with_plugins(ep for ep in list(iter_entry_points('mapbox.mapbox_commands')))
@click.group()
@cligj.verbose_opt
@cligj.quiet_opt
@click.option('--access-token', help="Your Mapbox access token.")
@click.version_option(version=mapbox.__version__, message='%(version)s')
@click.pass_context
def main_group(ctx, verbose, quiet, access_token):
    """This is the command line interface to Mapbox web services.

    Mapbox web services require an access token. Your token is shown
    on the https://www.mapbox.com/developers/api/ page when you are
    logged in. The token can be provided on the command line

      $ mbx --access-token MY_TOKEN ...

    or as an environment variable.

    \b
      $ export MapboxAccessToken=MY_TOKEN
      $ mbx ...

    """
    verbosity = verbose - quiet
    configure_logging(verbosity)
    ctx.obj = {}
    ctx.obj['verbosity'] = verbosity
    ctx.obj['access_token'] = access_token
