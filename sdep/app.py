"""
This file contains the `Sdep` class as well as any related classes and functions
necessary for creating and updating a static website on AWS.
"""

# pylint: disable=import-error

import os

import boto3

import simplejson as json

from .config import Config

class Sdep(object):
    """
    An instance of this `Sdep` class is responsible for defining all actions
    which can be taken on the specified static website.

    Args:
        config (Config): The configuration to use for this specific action.

    Returns:
        sdep: An instance of the `Sdep` class.
    """

    # Constant names of AWS objects.
    BUCKET_NAME = "bucket_name"

    # Default index and error.
    # @TODO This specification is temporary, as eventually we will make these
    # configurable options with `Config`.
    DEFAULT_INDEX_SUFFIX = "index.html"
    DEFAULT_ERROR_KEY = "404.html"

    def __init__(self, config):
        self._config = config

    def create(self):
        """
        Perform the initial creation of the static website on AWS. This command
        will perform the following actions:
        - Perform the initial upload of the static files.
        """
        pass

    def update(self):
        """
        Update the static website on AWS. This will perform the following
        actions:
        - Update static files that have changed.
        """
        pass