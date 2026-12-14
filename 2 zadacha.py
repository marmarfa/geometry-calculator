import re


def replace_all_ignore_case(s, old, new):
    """Replace every occurrence of old in s, ignoring letter case."""
    if old == "":
        raise ValueError("Искомая подстрока не должна быть пустой")

    return re.sub(re.escape(old), lambda match: new, s, flags=re.IGNORECASE)
