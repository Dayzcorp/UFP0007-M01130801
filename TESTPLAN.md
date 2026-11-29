# Test plan

Tests run on 29 November 2026 using Python in an isolated environment with scripted menu inputs. Each test used a fresh copy of the sample data unless stated otherwise. Student verification is still needed.

| No. | Test | Input | Expected result | Actual result | Result |
| --- | --- | --- | --- | --- | --- |
| 1 | Load and view | Option 1 with sample CSV | Four devices with correct warnings | All four displayed with correct warnings | Pass |
| 2 | Add computer | C03, New PC, Lab 3, online | Computer added and saved | Computer added and saved | Pass |
| 3 | Reload data | Restart with saved file, search c03 | Saved computer found | C03 found with correct details | Pass |
| 4 | Paper boundaries | Add printers with 0 and 100 | Both accepted; 0 needs attention | Both saved with correct warnings | Pass |
| 5 | Warning threshold | Update P01 to 19 then 20 | Warning at 19, OK at 20 | Correct messages; 20 saved | Pass |
| 6 | Invalid paper | abc, blank, -1, 101, then 50 | Reject invalid values and accept 50 | Error messages shown; 50 saved | Pass |
| 7 | Invalid menu and type | 9, x, blank; type 7 then 1 | Reject invalid choices and allow retry | Errors shown; computer added | Pass |
| 8 | Blank text | Blank ID, spaces for name, blank location, then valid values | Reject empty fields | Error shown and valid details saved | Pass |
| 9 | Duplicate ID | Add c01 when C01 exists | Reject duplicate | Duplicate rejected; four records remain | Pass |
| 10 | Missing ID | Search X99 | Device not found | Device not found displayed | Pass |
| 11 | Update computer | C02, Lab 4, bad status then online | Reject bad status; save new location and online status | Error shown; new details saved | Pass |
| 12 | Blank update | Update P01; press Enter for location and paper | Keep existing values | Library and 75 retained | Pass |
| 13 | Missing file | Start without devices.csv, view and exit | Empty list without crash; file created | Messages shown; empty file created | Pass |
| 14 | Empty CSV row | Add blank line to sample CSV | Load remaining records without crashing | Initially IndexError; after fix all four records loaded | Pass |

Final run: 14/14 passed. The empty CSV row issue was fixed and all tests were rerun.
