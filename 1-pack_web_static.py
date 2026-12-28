#!/usr/bin/python3
"""Fabric script that generates a .tgz archive from web_static."""
from datetime import datetime
import os
from fabric.api import local


def do_pack():
    """Generates a .tgz archive from the contents of web_static."""
    try:
        if not os.path.isdir("web_static"):
            return None
        if not os.path.isdir("versions"):
            local("mkdir -p versions")
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        archive_path = "versions/web_static_{}.tgz".format(timestamp)
        print("Packing web_static to {}".format(archive_path))
        result = local("tar -cvzf {} web_static".format(archive_path))
        if result.failed:
            return None
        size = os.path.getsize(archive_path)
        print("web_static packed: {} -> {}Bytes".format(archive_path, size))
        return archive_path
    except Exception:
        return None
