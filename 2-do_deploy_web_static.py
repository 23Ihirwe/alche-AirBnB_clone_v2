#!/usr/bin/python3
"""Distributes an archive to web servers using Fabric."""
from fabric.api import env, put, run
import os

env.hosts = ["100.58.119.5", "35.176.123.119"]
env.user = "ubuntu"


def do_deploy(archive_path):
    """Deploy an archive to both web servers."""
    if not os.path.exists(archive_path):
        return False

    try:
        file_name = archive_path.split("/")[-1]
        no_ext = file_name.split(".")[0]
        release_dir = "/data/web_static/releases/{}".format(no_ext)

        put(archive_path, "/tmp/")
        run("mkdir -p {}/".format(release_dir))
        run("tar -xzf /tmp/{} -C {}/".format(file_name, release_dir))
        run("rm /tmp/{}".format(file_name))
        run("mv {}/web_static/* {}/".format(release_dir, release_dir))
        run("rm -rf {}/web_static".format(release_dir))
        run("rm -rf /data/web_static/current")
        run("ln -s {} /data/web_static/current".format(release_dir))
        print("New version deployed!")
        return True
    except Exception:
        return False
