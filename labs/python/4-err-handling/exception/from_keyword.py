try:
    try:
        open("nofile.txt")
    except OSError as e:
        raise RuntimeError("unable to handle error e") from e
except RuntimeError as f:
    raise RuntimeError("unable to handle error f") from f