from django import template

register = template.Library()


@register.filter
def dict_lookup(dictionary, key):
    """Permite acessar valores de um dicionário usando uma chave dinâmica."""
    if isinstance(dictionary, dict):
        return dictionary.get(key, '')
    return ''
