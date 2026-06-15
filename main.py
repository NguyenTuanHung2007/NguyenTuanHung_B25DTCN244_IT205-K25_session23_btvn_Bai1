from file_helper import create_log_dir
from geo_calculator import calculate_distance
from time_estimator import predict_eta
from datetime import datetime

# Dữ liệu hệ thống
shipments = [
    {
        'id': 'TRK-001', 
        'from_lat': 21.0285, 'from_lon': 105.8542, 
        'to_lat': 10.8231, 'to_lon': 106.6297, 
        'depart': '2026-06-10 08:00:00', 
        'deadline': '2026-06-11 12:00:00'
    },
    {
        'id': 'TRK-002', 
        'from_lat': 21.0285, 'from_lon': 105.8542, 
        'to_lat': 16.0544, 'to_lon': 108.2022, 
        'depart': '2026-06-10 09:30:00', 
        'deadline': '2026-06-10 15:00:00'
    },
]

def run_system():
    print('====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======')
    
    # Khởi tạo thư mục log an toàn
    if create_log_dir('logs'):
        print('[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.')
    else:
        print('[INFO] Hệ thống lưu trữ log đã sẵn sàng.')
        
    print('-' * 75)

    for s in shipments:
        # 1. Tính khoảng cách
        dist = calculate_distance(s['from_lat'], s['from_lon'], s['to_lat'], s['to_lon'])
        
        # 2. Dự báo ETA
        eta = predict_eta(s['depart'], dist)
        
        # 3. Kiểm tra Deadline
        deadline = datetime.strptime(s['deadline'], '%Y-%m-%d %H:%M:%S')
        
        status_icon = 'AN TOÀN'
        status_msg = '(Kịp tiến độ trước deadline)'
        
        if eta > deadline:
            status_icon = 'CẢNH BÁO'
            status_msg = f'(Trễ hạn! Deadline yêu cầu lúc {deadline.strftime('%H:%M:%S')})'

        # Hiển thị kết quả
        print(f'[CHUYẾN XE {s['id']}]')
        print(f' + Khoảng cách vận chuyển: {dist:.2f} km')
        print(f' + Thời gian khởi hành: {s['depart']}')
        print(f' + Dự kiến cập bến (ETA): {eta.strftime('%Y-%m-%d %H:%M:%S')}')
        print(f' + Trạng thái: {status_icon} {status_msg}')
        print()

    print('=' * 56)

if __name__ == '__main__':
    run_system()