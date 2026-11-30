import unittest
from pathlib import Path
import sys
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.data_processing import load_datasets, clean_datasets, build_analysis_frame
from src.analytics import summary_statistics, student_performance, subject_performance, grade_distribution, attendance_analysis

class AnalyticsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw=load_datasets(ROOT/'data/raw')
        cls.clean,cls.log=clean_datasets(cls.raw)
        cls.df=build_analysis_frame(cls.clean)
    def test_student_count_preserved(self):
        self.assertEqual(self.clean['students'].shape[0],40)
    def test_marks_range(self):
        self.assertTrue(self.df['percentage'].between(0,100).all())
    def test_summary_statistics(self):
        s=summary_statistics(self.df)
        self.assertGreaterEqual(s['mean'],0); self.assertLessEqual(s['mean'],100)
        self.assertLessEqual(s['minimum'],s['maximum'])
    def test_student_ranking(self):
        x=student_performance(self.df)
        self.assertTrue(x['average_marks'].is_monotonic_decreasing)
    def test_subject_aggregation(self):
        self.assertEqual(len(subject_performance(self.df)),5)
    def test_grade_distribution(self):
        self.assertEqual(grade_distribution(self.df)['count'].sum(),len(self.df))
    def test_attendance_valid(self):
        a=attendance_analysis(self.clean['attendance'])
        self.assertTrue(a['attendance_percentage'].between(0,100).all())
    def test_cleaning_log(self):
        self.assertTrue(any('removed' in line for line in self.log))
if __name__=='__main__': unittest.main()
