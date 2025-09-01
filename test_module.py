import unittest
import pandas as pd
import matplotlib.pyplot as plt
from time_series_visualizer import load_data, clean_data, draw_line_plot, draw_bar_plot, draw_box_plot

class TestTimeSeriesVisualizer(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        try:
            self.df = load_data()
            self.df_clean = clean_data(self.df)
        except FileNotFoundError:
            self.skipTest("Data file not found")
    
    def test_load_data(self):
        """Test that data is loaded correctly."""
        self.assertIsInstance(self.df, pd.DataFrame)
        self.assertIn('value', self.df.columns)
    
    def test_clean_data(self):
        """Test that data cleaning removes outliers correctly."""
        original_count = len(self.df)
        cleaned_count = len(self.df_clean)
        self.assertLess(cleaned_count, original_count)
    
    def test_draw_line_plot(self):
        """Test that line plot is created successfully."""
        fig = draw_line_plot()
        self.assertIsInstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_draw_bar_plot(self):
        """Test that bar plot is created successfully."""
        fig = draw_bar_plot()
        self.assertIsInstance(fig, plt.Figure)
        plt.close(fig)
    
    def test_draw_box_plot(self):
        """Test that box plot is created successfully."""
        fig = draw_box_plot()
        self.assertIsInstance(fig, plt.Figure)
        plt.close(fig)

if __name__ == '__main__':
    unittest.main()
