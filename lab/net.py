"""The errors a real AI service can send back, for the pretend network in Lesson 2.2."""


class Busy(Exception):
    """HTTP 429: too many calls. Wait, then try again."""


class BadRequest(Exception):
    """HTTP 400: the request itself is wrong. Trying again won't help."""
