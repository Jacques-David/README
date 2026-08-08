# Application with bug

def calculate_total(items):
    # BUG: This will fail when items is empty
    total = 0
    for item in items:
        total += item['price']
    return total