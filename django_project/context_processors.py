from . import settings


def tinywiki(request):
    return {
        'tinywiki_home': settings.TINYWIKI_HOME,
    }
