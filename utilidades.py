def print_resultado_teste(resultado):
    if resultado:
        return "\033[92mPASSOU\033[0m"
    else:
        return "\033[91mFALHOU\033[0m"
