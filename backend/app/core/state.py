CURRENT_CONTEXT = {
    "app": None,
    "site": None
}

def set_context(app=None, site=None):
    if app is not None:
        CURRENT_CONTEXT["app"] = app
    if site is not None:
        CURRENT_CONTEXT["site"] = site

def get_context():
    return CURRENT_CONTEXT.copy()

def clear_context():
    CURRENT_CONTEXT["app"] = None
    CURRENT_CONTEXT["site"] = None