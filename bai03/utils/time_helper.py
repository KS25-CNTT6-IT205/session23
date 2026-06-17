import datetime

def calculate_eta(depart_time_str, duration_min):
    depart_time = datetime.datetime.strptime(depart_time_str, "%Y-%m-%d %H:%M:%S")
    eta = depart_time + datetime.timedelta(minutes=duration_min)
    return eta
