import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

# ------------------------------------------------------------------------------
# 1. Data Mockup (Replace this with pd.read_excel('portfolio_data.xlsx'))
# ------------------------------------------------------------------------------
# For scaffolding purposes, we'll create a dummy dataframe representing your current holdings
dummy_holdings = pd.DataFrame(
    {
        "Asset Class": ["Stock", "Stock", "ETF", "Bond", "Cash"],
        "Asset Name": [
            "Apple Inc.",
            "Microsoft",
            "Vanguard S&P 500",
            "US Treasury",
            "EUR Cash",
        ],
        "Value": [15000, 12000, 25000, 10000, 5000],
    }
)

# Example Chart: Portfolio Allocation
fig_allocation = px.pie(dummy_holdings, values="Value", names="Asset Class", hole=0.4)
fig_allocation.update_layout(
    margin=dict(t=0, b=0, l=0, r=0),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    showlegend=True,
)

# ------------------------------------------------------------------------------
# 2. App Initialization & Tailwind CSS Setup
# ------------------------------------------------------------------------------
app = dash.Dash(__name__, external_scripts=[{"src": "https://cdn.tailwindcss.com"}])

# Set the page background to a soft, modern gray
app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>Portfolio Dashboard</title>
        {%favicon%}
        {%css%}
    </head>
    <body class="bg-slate-50 font-sans text-slate-800">
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
"""

# ------------------------------------------------------------------------------
# 3. Layout Design
# ------------------------------------------------------------------------------
app.layout = html.Div(
    [
        # Navbar
        html.Nav(
            [
                html.Div(
                    [
                        html.H1(
                            "Financial Portfolio",
                            className="text-2xl font-bold text-slate-800",
                        ),
                        html.P(
                            "Overview & Analytics", className="text-sm text-slate-500"
                        ),
                    ],
                    className="container mx-auto px-6 py-4 flex justify-between items-center",
                )
            ],
            className="bg-white shadow-sm mb-8",
        ),
        # Main Content Container
        html.Div(
            [
                # KPI Cards Row
                html.Div(
                    [
                        # Card 1: Total Value
                        html.Div(
                            [
                                html.P(
                                    "Total Portfolio Value",
                                    className="text-sm font-semibold text-slate-500 uppercase tracking-wide",
                                ),
                                html.H2(
                                    "$67,000.00",
                                    className="text-3xl font-bold text-slate-800 mt-2",
                                ),
                                html.P(
                                    "+2.4% this month",
                                    className="text-sm text-emerald-500 mt-1 font-medium",
                                ),
                            ],
                            className="bg-white p-6 rounded-xl shadow-sm border border-slate-100",
                        ),
                        # Card 2: Cash Balance
                        html.Div(
                            [
                                html.P(
                                    "Available Cash",
                                    className="text-sm font-semibold text-slate-500 uppercase tracking-wide",
                                ),
                                html.H2(
                                    "$5,000.00",
                                    className="text-3xl font-bold text-slate-800 mt-2",
                                ),
                                html.P(
                                    "Across all currencies",
                                    className="text-sm text-slate-400 mt-1",
                                ),
                            ],
                            className="bg-white p-6 rounded-xl shadow-sm border border-slate-100",
                        ),
                        # Card 3: Top Performer
                        html.Div(
                            [
                                html.P(
                                    "Top Performer",
                                    className="text-sm font-semibold text-slate-500 uppercase tracking-wide",
                                ),
                                html.H2(
                                    "Apple Inc.",
                                    className="text-3xl font-bold text-slate-800 mt-2",
                                ),
                                html.P("AAPL", className="text-sm text-slate-400 mt-1"),
                            ],
                            className="bg-white p-6 rounded-xl shadow-sm border border-slate-100",
                        ),
                    ],
                    className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8",
                ),
                # Charts Row
                html.Div(
                    [
                        # Chart 1: Allocation
                        html.Div(
                            [
                                html.H3(
                                    "Asset Allocation",
                                    className="text-lg font-semibold text-slate-800 mb-4",
                                ),
                                dcc.Graph(
                                    figure=fig_allocation,
                                    config={"displayModeBar": False},
                                ),
                            ],
                            className="bg-white p-6 rounded-xl shadow-sm border border-slate-100 col-span-1 md:col-span-1",
                        ),
                        # Chart 2: Performance (Placeholder)
                        html.Div(
                            [
                                html.H3(
                                    "Performance History",
                                    className="text-lg font-semibold text-slate-800 mb-4",
                                ),
                                html.Div(
                                    [
                                        html.P(
                                            "Line chart placeholder: Value over time",
                                            className="text-slate-400 text-center mt-20",
                                        )
                                    ],
                                    className="h-64 bg-slate-50 rounded-lg border-2 border-dashed border-slate-200 flex items-center justify-center",
                                ),
                            ],
                            className="bg-white p-6 rounded-xl shadow-sm border border-slate-100 col-span-1 md:col-span-2",
                        ),
                    ],
                    className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8",
                ),
                # Transactions Table (Placeholder)
                html.Div(
                    [
                        html.H3(
                            "Recent Activity",
                            className="text-lg font-semibold text-slate-800 mb-4",
                        ),
                        html.Div(
                            [
                                html.P(
                                    "Data table placeholder: Load Excel transactions here",
                                    className="text-slate-400",
                                )
                            ],
                            className="p-4 bg-slate-50 rounded-lg border-2 border-dashed border-slate-200",
                        ),
                    ],
                    className="bg-white p-6 rounded-xl shadow-sm border border-slate-100",
                ),
            ],
            className="container mx-auto px-6 pb-12",
        ),
    ]
)

# ------------------------------------------------------------------------------
# 4. Run the Server
# ------------------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
