# Algorithms and Pseudocode

## 1. Import records
1. Start.
2. Read students, marks and attendance CSV files.
3. Check required columns.
4. If a required file or column is missing, raise a clear error.
5. Return the data tables.

**Pseudocode**
```
START
FOR each dataset name
    READ corresponding CSV
    CHECK required columns
    IF columns missing THEN REPORT error
END FOR
RETURN datasets
STOP
```

## 2. Clean datasets
1. Copy imported tables.
2. Remove duplicate rows.
3. Trim whitespace in identifiers and names.
4. Convert numeric columns to numeric types.
5. Remove missing or invalid marks and attendance counts.
6. Remove academic rows whose roll number is absent from the student table.
7. Save cleaned tables and a cleaning log.

**Pseudocode**
```
FOR each table
    REMOVE duplicate rows
    NORMALISE text fields
END FOR
CONVERT numeric fields
REMOVE marks outside 0..maximum_marks
REMOVE attendance where total <= 0 OR attended < 0 OR attended > total
REMOVE blank student identifiers
KEEP only rows linked to valid students
SAVE cleaned tables
```

## 3. Calculate statistics
```
READ valid percentages into a NumPy array
IF array is empty THEN REPORT no data
CALCULATE mean, median, maximum, minimum, standard deviation
DISPLAY results
```

## 4. Identify toppers
```
GROUP marks by student
CALCULATE each student's average percentage
SORT averages from highest to lowest
DISPLAY first student(s)
```

## 5. Grade distribution
```
FOR each percentage
    ASSIGN A+ if >= 90
    ELSE A if >= 80
    ELSE B if >= 70
    ELSE C if >= 60
    ELSE D if >= 50
    ELSE F
COUNT records in each grade
```

## 6. Attendance analysis
```
FOR each attendance record
    attendance_percentage = attended_classes / total_classes * 100
GROUP/COMPARE percentages
COUNT records below the 75% reference threshold
```

## 7. Subject and semester analysis
```
GROUP marks by subject (or semester)
CALCULATE average, minimum, maximum and student count
SORT by average
REPORT strongest and weakest groups
```

## 8. Dashboard generation
```
LOAD cleaned and joined analysis data
CALCULATE KPI values and grouped summaries
CREATE dashboard panels and charts
ADD titles, axes and reference threshold
SAVE PNG dashboard and individual charts
STOP
```
