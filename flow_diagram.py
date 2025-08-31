from graphviz import Digraph

# Create a new directed graph
dot = Digraph('DataFlow', comment='Research Project Data Flow Diagram', engine='dot')
dot.attr(rankdir='TB') # Top to bottom orientation
dot.attr(bgcolor='white')

# Define nodes with styles
node_style = 'box'
blue_fill = '#4a90e2'
gray_fill = '#b0b0b0'
light_blue_fill = '#a0c4ff'
green_fill = '#9cff9c'

# Wearable Devices / Smartphones
dot.node('A', 'Wearable Devices / Smartphones\n(Heart Rate, Steps, Sleep)', shape=node_style, style='filled', fillcolor=blue_fill, fontcolor='white')
# Health APIs
dot.node('B', 'Health APIs\n(Google Fit / Apple HealthKit)', shape=node_style, style='filled', fillcolor=blue_fill, fontcolor='white')
# Mobile App (Flutter App)
dot.node('C', 'Mobile App\n(Flutter App)', shape=node_style, style='filled', fillcolor=light_blue_fill)
# Data Preprocessing Module
dot.node('D', 'Data Preprocessing Module\n(Cleaning, Alignment, Extraction)', shape=node_style, style='filled', fillcolor=gray_fill)
# Firebase (Realtime DB & Storage)
dot.node('E', 'Firebase\n(Realtime DB & Storage)', shape=node_style, style='filled', fillcolor=gray_fill)
# ML Model
dot.node('F', 'ML Model\n(Activity Recognition, Stress Level)', shape=node_style, style='filled', fillcolor=blue_fill, fontcolor='white')
# Recommendation Engine
dot.node('G', 'Recommendation Engine\n(Personalized Health Advice)', shape=node_style, style='filled', fillcolor=green_fill)

# Define edges (data flow)
# Wearable Devices -> Health APIs -> Mobile App
dot.edge('A', 'B', label='Syncs Data')
dot.edge('B', 'C', label='Fetches Data')

# Mobile App -> Data Preprocessing -> Firebase
dot.edge('C', 'D', label='Forwards Raw Data')
dot.edge('D', 'E', label='Stores Cleaned Data')

# Firebase -> ML Model -> Mobile App
dot.edge('E', 'F', label='Fetches Data')
dot.edge('F', 'C', label='Returns Prediction')

# ML Model -> Recommendation Engine -> Mobile App
dot.edge('F', 'G', label='Sends Model Output')
dot.edge('G', 'C', label='Returns Advice')

# Render the diagram to a PNG file
dot.render('data_flow_diagram', view=False, format='png')
print("Diagram saved as data_flow_diagram.png")