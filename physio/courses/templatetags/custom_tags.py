from django import template
from decimal import Decimal

register = template.Library()

@register.simple_tag
def cal_sellprice(price, discount):
    try:
        price = float(price)
        discount = float(discount)
        return round(price - (price * discount / 100))
    except (TypeError, ValueError):
        return price

@register.filter
def rupee(price):
    return f'₹{price}'

@register.filter(name='addclass')
def addclass(field, css):
    return field.as_widget(attrs={"class": css})