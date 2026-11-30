# Sample Dry Run and Manual Calculation

This dry run uses one included synthetic record. It illustrates the calculation path; the program's full dataset output is produced by running `python -m src.main`.

Assume a student obtains 72 marks out of 90 in a subject:

1. Percentage = (72 / 90) × 100 = 80%.
2. Under the documented demonstration grade bands, 80% receives grade A.
3. If a student has three subject percentages 80, 70 and 90, their average is (80 + 70 + 90) / 3 = 80%.
4. If the student attended 54 of 60 classes, attendance = (54 / 60) × 100 = 90%.
5. Since 90% is above the illustrative 75% reference threshold, this record is not counted in the below-threshold attendance group.

## Executed dataset snapshot
- Students: 40
- Student-subject mark records: 200
- Mean mark percentage: 69.16%
- Median mark percentage: 71.00%
- Highest observed subject mark: 100.00%
- Lowest observed subject mark: 18.00%
- Population standard deviation: 17.38 percentage points

All snapshot values above are calculated from the generated synthetic demonstration dataset, not real institutional records.
