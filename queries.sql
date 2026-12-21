-- 1. Which devices need repair, and who has them?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- 2. How many devices are active, under repair or spare?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY status;

-- 3. What can staff issue as a spare, and where is it kept?
SELECT device_id, device_type, assigned_to AS location
FROM devices
WHERE status = 'Spare'
ORDER BY device_id;
