# trade/utils.py

import re


def slugify(name):

    return re.sub(
        r"[^a-z0-9]+",
        "_",
        name.lower()
    ).strip("_")