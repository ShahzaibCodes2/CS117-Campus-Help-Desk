# Campus Computer Lab Help Desk

M. Shahzaib Bashir · ID 592415 · CS-117

### 1. Design

I kept the report form and the instructions on one page. Students pick a device from the list, describe the fault and show the note to the lab assistant. Choosing the ID from a list avoids typing errors. The page does not collect names or passwords.

### 2. Browser requests

I ran the Python server on port 8000 and checked the Network panel in Chrome. The server returned **200 OK** for `index.html`. I requested `missing.css` on purpose. The **404** means the server answered but could not find that file.

| index.html · 200 | missing.css · 404 |
| --- | --- |
| ![Chrome showing 200 OK for index.html](evidence/http-200.png) | ![Chrome showing 404 File not found for missing.css](evidence/http-404.png) |

### 3. Device records

I trimmed the spaces around D202’s device type and used consistent capital letters for types and statuses. Both D203 rows described the same printer in Lab A. I used the first row’s **Repair** status for the missing value and kept one record. I imported the six clean rows into SQLite with `device_id` as the primary key.

| Query | Result |
| --- | --- |
| Devices needing repair | D203 printer (Lab A) and D206 desktop (Bilal) |
| Devices by status | 3 active, 2 in repair, 1 spare |
| Spare equipment | D205 router in Store |

### 4. Backup tests

I multiplied the total MB by 8 and divided by Mbps to get seconds. I used 1 GB = 1024 MB. My extra feature warns when the backup leaves less than 10% of the available space.

| Files and sizes in MB | Space and speed | Prediction | Actual result |
| --- | --- | --- | --- |
| 2 files, 256 and 512 | 1 GB, 64 Mbps | Fits in 96 s | 768 MB, 96 s, 256 MB left |
| 1 file, tried 0, −4, then 512 | 1 GB, 32 Mbps | Reject twice, then 128 s | Two retries, 512 MB, 128 s |
| 1 file, 960 | 1 GB, 80 Mbps | Fits with a warning | 96 s, 64 MB left, warning shown |
| 2 files, 800 and 480 | 1 GB, 64 Mbps | Short by 256 MB | 1,280 MB, 160 s, 256 MB short |

### 5. Cloud and virtual machine plan

I would keep the working database on the lab computer and save dated copies in approved cloud storage (SaaS). GitHub is also SaaS. I would try Linux tools in a local Ubuntu VM using a copy of the data.

In an offline sharing test, I gave a reviewer read access to `devices_clean.csv`. Reading worked (200), but editing failed (403). After I removed access, reading failed too (403).

| Risk | Precaution |
| --- | --- |
| Wrong person gets the file | Check the account and give view-only access. |
| A bad edit syncs to the backup | Keep dated copies and test a restore. |
| A Linux tool changes lab files | Use sample files and keep host folders separate. |

### 6. Problem and improvement

On my laptop, the Copy button was partly below the screen. I reduced the spacing on shorter screens and checked the full form again. I would next load the device list from the inventory so a new device only needs to be added once.
