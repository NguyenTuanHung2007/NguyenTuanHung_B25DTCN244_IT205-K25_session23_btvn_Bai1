from datetime import datetime, timedelta

def predict_eta(departure_str, distance_km, speed=60):
    '''Tính toán thời gian dự kiến đến nơi (ETA)'''
    dep_time = datetime.strptime(departure_str, '%Y-%m-%d %H:%M:%S')
    
    # Thời gian di chuyển (giờ) = Quãng đường / Vận tốc
    travel_hours = distance_km / speed
    
    # ETA = Thời gian khởi hành + thời gian di chuyển
    eta = dep_time + timedelta(hours=travel_hours)
    return eta