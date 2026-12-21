# Campus Computer Lab Help Desk

M. Shahzaib Bashir · ID 592415 · CS-117

[Lab report and screenshots](report.md) · [Backup warning pull request](https://github.com/Coder-Pro-Max1/CS117-Campus-Help-Desk/pull/1)

## Help desk page

Run `python -m http.server 8000 --bind 127.0.0.1` in the project folder. Open [localhost:8000](http://localhost:8000/). Pick a device, describe the fault and copy the note or show it at the front desk. The page does not store or send the text. Press Ctrl+C to stop the server.

## Inventory

`devices_raw.csv` contains the seven starter rows. `devices_clean.csv` contains one row per device. Open `devices.db` in DB Browser for SQLite. In **Execute SQL**, open `queries.sql` and run each statement to see the repair list, device counts and spare equipment.

## Backup estimate

Run `python backup_estimator.py` with Python 3. Enter the file count, each size in MB, the available space in GB and the transfer speed in Mbps. The estimate uses 1 GB = 1024 MB and assumes a steady connection.
