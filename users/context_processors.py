from .translations import TRANSLATIONS

def language_processor(request):
    lang = request.session.get('lang', 'en')
    return {
        'current_language': lang,
        't': TRANSLATIONS.get(lang, TRANSLATIONS['en'])
    }
