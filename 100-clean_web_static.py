#!/usr/bin/python3
"""Deletes out-of-date archives locally and on web servers."""
from fabric.api import env, lcd, local, cd, run
import os

env.hosts = ["100.58.119.5", "35.176.123.119"]


def do_clean(number=0):
    """Delete out-of-date archives, keeping the specified number."""
    number = 1 if int(number) == 0 else int(number)

    archives = sorted(os.listdir("versions"))
    [archives.pop() for _ in range(number)]
    with lcd("versions"):
        [local("rm ./{}".format(a)) for a in archives]

    with cd("/data/web_static/releases"):
        archives = run("ls -tr").split()
        archives = [a for a in archives if "web_static_" in a]
        [archives.pop() for _ in range(number)]
        [run("rm -rf ./{}".format(a)) for a in archives]
