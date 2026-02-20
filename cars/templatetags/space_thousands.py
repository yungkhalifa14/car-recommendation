from django import template

register = template.Library()

def space_thousands(value):
    try:
        value = int(float(value))
        s = str(value)
        # Insert a space every 3 digits from the right, but no trailing space
        parts = []
        while s:
            parts.insert(0, s[-3:])
            s = s[:-3]
        return ' '.join(parts)
    except (ValueError, TypeError):
        return value

register.filter('space_thousands', space_thousands)
