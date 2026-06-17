import math

def calculate_distance(lat1, lon1, lat2, lon2):
    dx = lat2 - lat1
    dy = lon2 - lon1
    return math.sqrt(dx**2 + dy**2) * 111
