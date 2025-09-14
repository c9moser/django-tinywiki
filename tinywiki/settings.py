from pathlib import Path
from django.conf import settings

TINYWIKI_USER_CONFIG = getattr(settings,
                               "TINYWIKI_USER_CONFIG", 
                               {
                                   "username":"TinyWiki",
                                   "email":"tinywiki@example.com"
                               })

TINYWIKI_USER_LOOKUP = getattr(settings,
                               "TINYWIKI_USER_LOOKUP",
                               {'username':"TinyWiki"})

TINYWIKI_BOOSTRAP_TAGS = {
    'img': {
        'class':'img-fluid',
    }
}
