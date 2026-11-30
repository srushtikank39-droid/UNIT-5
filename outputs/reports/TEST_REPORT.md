# Automated Test Report

Command: `python -m unittest discover -s tests -v`

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_attendance_valid (test_analytics.AnalyticsTests.test_attendance_valid) ... ok
test_cleaning_log (test_analytics.AnalyticsTests.test_cleaning_log) ... ok
test_grade_distribution (test_analytics.AnalyticsTests.test_grade_distribution) ... ok
test_marks_range (test_analytics.AnalyticsTests.test_marks_range) ... ok
test_student_count_preserved (test_analytics.AnalyticsTests.test_student_count_preserved) ... ok
test_student_ranking (test_analytics.AnalyticsTests.test_student_ranking) ... ok
test_subject_aggregation (test_analytics.AnalyticsTests.test_subject_aggregation) ... ok
test_summary_statistics (test_analytics.AnalyticsTests.test_summary_statistics) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.022s

OK

```

Exit code: 0

Tests cover dataset cleaning, numeric bounds, statistics, student ranking, subject aggregation, grade totals and attendance bounds.
