CURRENT_CONTEXT = {
    "app": None,
    "site": None,
    "window_title": None
}


def set_context(app=None, site=None, window_title=None):
    if app is not None:
        CURRENT_CONTEXT["app"] = app
    if site is not None:
        CURRENT_CONTEXT["site"] = site
    if window_title is not None:
        CURRENT_CONTEXT["window_title"] = window_title


def get_context():
    return CURRENT_CONTEXT.copy()


def clear_context():
    CURRENT_CONTEXT["app"] = None
    CURRENT_CONTEXT["site"] = None
    CURRENT_CONTEXT["window_title"] = None