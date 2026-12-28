#!/usr/bin/python3
"""Fabric script that distributes an archive to the web servers."""
import os
from fabric.api import env, put, run

env.hosts = ['18.130.247.63', '13.135.165.99']
env.user = 'ubuntu'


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
