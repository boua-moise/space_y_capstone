SpaceX Dash dashboard (IBM Capstone)

Files required in the same directory:
- spacex-dash-app.py
- spacex_launch_dash.csv

Install: python -m pip install pandas dash plotly
Run:     python spacex-dash-app.py
Open:    http://127.0.0.1:8050

The dashboard implements the four tasks in the IBM Plotly Dash lab:
1) launch-site dropdown (including ALL)
2) pie chart of successful launches by site, or success/failure at one site
3) payload range slider
4) payload-vs-outcome scatter plot coloured by booster version category.
