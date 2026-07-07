CREATE DATABASE IF NOT EXISTS parking;

Use parking;

CREATE TABLE parking_slots(
	id INT AUTO_INCREMENT PRIMARY KEY,
    slot_code VARCHAR(50) NOT NULL,
    zone_name VARCHAR(255) NOT NULL,
    max_weight INT NOT NULL,
    is_available TINYINT(1) DEFAULT 1
);

INSERT INTO parking_slots(slot_code, zone_name, max_weight, is_available) 
VALUES
('P-B-02', 'Khu vực xe 7 chỗ', 4000, true),
('P-A-01', 'Khu vực xe máy', 2000, true),
('P-B-03', 'Khu vực xe 4 chỗ VIP', 5000, false),
('P-C-01', 'Khu vực xe khách 16 chỗ', 8000, true);

SELECT * FROM parking_slots;
