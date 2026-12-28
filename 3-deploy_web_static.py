#!/usr/bin/python3
"""Fabric script that creates and distributes an archive to web servers."""
from datetime import datetime
import os
from fabric.api import env, local, put, run, runs_once

env.hosts = ['18.130.247.63', '13.135.165.99']
env.user = 'ubuntu'


@runs_once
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


def do_deploy(archive_path):
    """Distributes an archive to the web servers.

    Args:
        archive_path (str): Path to the archive to deploy.

    Returns:
        bool: True if all operations succeed, False otherwise.
    """
    if not archive_path or not os.path.isfile(archive_path):
        return False

    try:
        filename = os.path.basename(archive_path)
        name = os.path.splitext(filename)[0]
        tmp_path = "/tmp/{}".format(filename)
        release_dir = "/data/web_static/releases/{}/".format(name)

        if put(archive_path, tmp_path).failed:
            return False
        if run("mkdir -p {}".format(release_dir)).failed:
            return False
        if run("tar -xzf {} -C {}".format(tmp_path, release_dir)).failed:
            return False
        if run("rm {}".format(tmp_path)).failed:
            return False
        if run("mv {}web_static/* {}".format(
                release_dir, release_dir)).failed:
            return False
        if run("rm -rf {}web_static".format(release_dir)).failed:
            return False
        if run("rm -rf /data/web_static/current").failed:
            return False
        if run("ln -s {} /data/web_static/current".format(
                release_dir)).failed:
            return False
        print("New version deployed!")
        return True
    except Exception:
        return False


def deploy():
    """Creates and distributes an archive to the web servers."""
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
