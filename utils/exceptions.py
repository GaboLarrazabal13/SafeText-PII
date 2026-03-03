class DetectorError(Exception):
    """Raised by a detector when internal processing fails.

    The engine catches these and logs them without propagating to callers.
    """  
    pass
