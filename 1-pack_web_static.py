#!/usr/bin/python3
"""Generates a .tgz archive from the contents of the web_static folder."""
from datetime import datetime
from fabric.api import local
import os


def do_pack():
    """Pack web_static files into a timestamped .tgz archive."""
    try:
        if not os.path.isdir("versions"):
            os.makedirs("versions")
        now = datetime.now().strftime("%Y%m%d%H%M%S")
        archive_path = "versions/web_static_{}.tgz".format(now)
        local("tar -cvzf {} web_static".format(archive_path))
        return archive_path
    except Exception:
        return None
