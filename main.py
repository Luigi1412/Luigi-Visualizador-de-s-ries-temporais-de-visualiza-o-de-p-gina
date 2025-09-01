# Import the tests
from test_module import *

# Import the functions to test
from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

# Test the functions
if __name__ == "__main__":
    print("Testing time series visualizer...")
    
    # Test line plot
    print("Testing line plot...")
    line_fig = draw_line_plot()
    print("Line plot created successfully!")
    
    # Test bar plot
    print("Testing bar plot...")
    bar_fig = draw_bar_plot()
    print("Bar plot created successfully!")
    
    # Test box plot
    print("Testing box plot...")
    box_fig = draw_box_plot()
    print("Box plot created successfully!")
    
    print("All tests completed successfully!")
