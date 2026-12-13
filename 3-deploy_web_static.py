#!/usr/bin/python3
"""Creates and distributes an archive to web servers."""
from datetime import datetime
from fabric.api import env, local, put, run
import os

env.hosts = ["100.58.119.5", "35.176.123.119"]
env.user = "ubuntu"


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


def deploy():
    """Create and distribute an archive to the web servers."""
    archive_path = do_pack()
    if archive_path is None:
        return False
    return do_deploy(archive_path)
