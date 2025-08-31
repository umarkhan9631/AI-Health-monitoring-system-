import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# Data for the Gantt Chart
data = {
    'Task Name': [
        'A. Requirements Gathering and Planning',
        'B. Development Environment Setup',
        'C. Data Collection and Preprocessing',
        'D. Machine Learning Model Development',
        'E. Model Deployment and Edge Inference'
    ],
    'Start Date': [
        '2025-05-05',
        '2025-05-26',
        '2025-06-16',
        '2025-07-11',
        '2025-08-06'
    ],
    'End Date': [
        '2025-05-25',
        '2025-06-15',
        '2025-07-10',
        '2025-08-05',
        '2025-08-15'
    ]
}

df = pd.DataFrame(data)

# Convert dates to datetime objects
df['Start Date'] = pd.to_datetime(df['Start Date'])
df['End Date'] = pd.to_datetime(df['End Date'])

# Convert dates to numerical values for plotting
# Matplotlib internally represents dates as floating point numbers
df['Start Num'] = mdates.date2num(df['Start Date'])
df['End Num'] = mdates.date2num(df['End Date'])
df['Duration Num'] = df['End Num'] - df['Start Num']

# Create the Gantt chart
fig, ax = plt.subplots(figsize=(12, 6))

# Define colors for tasks (optional, just for visual distinction)
colors = ['#ADD8E6', '#90EE90', '#FFD700', '#FFB6C1', '#DDA0DD'] # Light blue, Light green, Gold, Pink, Plum

# Plot bars for each task
for i, row in df.iterrows():
    ax.barh(
        y=row['Task Name'],
        width=row['Duration Num'],
        left=row['Start Num'],
        height=0.6,
        color=colors[i % len(colors)], # Cycle through colors
        edgecolor='black'
    )

# Set x-axis limits (add some padding)
min_date = df['Start Date'].min() - timedelta(days=5)
max_date = df['End Date'].max() + timedelta(days=5)
ax.set_xlim(mdates.date2num(min_date), mdates.date2num(max_date))

# Format x-axis (dates)
# Using AutoDateLocator to automatically determine appropriate intervals
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %d, %Y'))
plt.xticks(rotation=45, ha='right')

# Add labels and title
ax.set_xlabel('Timeline')
ax.set_ylabel('Project Tasks')
ax.set_title('Project Gantt Chart (Estimated Timeline)')
ax.invert_yaxis() # To display tasks from top to bottom in order

plt.grid(True, linestyle='--', alpha=0.7, axis='x') # Grid only on x-axis for better readability
plt.tight_layout()

# Save the plot
plt.savefig('project_gantt_chart_corrected.png')