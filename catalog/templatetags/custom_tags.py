from django import template

register = template.Library()


@register.filter
def extired(value):
    return f"!!!"

@register.filter
def lover(value):
    return ""