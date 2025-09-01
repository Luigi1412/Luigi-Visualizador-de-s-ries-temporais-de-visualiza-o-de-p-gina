import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
def load_data():
    df = pd.read_csv('fcc-forum-pageviews.csv', parse_dates=['date'])
    df.set_index('date', inplace=True)
    return df

# Clean data
def clean_data(df):
    # Filter out days when the page views were in the top 2.5% of the dataset or bottom 2.5% of the dataset
    df_clean = df[
        (df['value'] >= df['value'].quantile(0.025)) & 
        (df['value'] <= df['value'].quantile(0.975))
    ]
    return df_clean

def draw_line_plot():
    # Draw line plot
    df = load_data()
    df_clean = clean_data(df)
    
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(df_clean.index, df_clean['value'], color='red', linewidth=1)
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    # Save image and return fig (don't change this part)
    fig.savefig('examples/Figure_1.png')
    return fig

def draw_bar_plot():
    # Copy and modify data for monthly bar plot
    df = load_data()
    df_clean = clean_data(df)
    
    # Create a copy of the dataframe
    df_bar = df_clean.copy()
    
    # Add year and month columns
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    
    # Group by year and month, calculate mean
    df_bar = df_bar.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Draw bar plot
    fig = df_bar.plot(kind='bar', figsize=(10, 6)).figure
    
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.legend(title='Months', labels=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save image and return fig (don't change this part)
    fig.savefig('examples/Figure_2.png')
    return fig

def draw_box_plot():
    # Prepare data for box plots (this part is done!)
    df = load_data()
    df_clean = clean_data(df)
    
    # Create a copy of the dataframe
    df_box = df_clean.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = [d.year for d in df_box.date]
    df_box['month'] = [d.strftime('%b') for d in df_box.date]

    # Draw box plots (using Seaborn)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    # Year-wise box plot
    sns.boxplot(data=df_box, x='year', y='value', ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    
    # Month-wise box plot
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(data=df_box, x='month', y='value', ax=ax2, order=month_order)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    
    plt.tight_layout()
    
    # Save image and return fig (don't change this part)
    fig.savefig('examples/Figure_3.png')
    return fig
