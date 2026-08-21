import plotly.graph_objects as go
import pandas as pd

def pred_figure(y_test: pd.Series, y_pred: pd.Series, data: pd.DataFrame, mae: float):
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=data["year"],
        y=y_test * 100,
        mode="lines",
        name="True Change",
        marker_color="blue",
        hovertemplate="%{x} | %{y:.1f}% true change<extra></extra>"
    ))

    fig.add_trace(go.Scatter(
        x=data["year"],
        y=y_pred * 100,
        mode="lines",
        name="Predicted Change",
        marker_color="red",
        hovertemplate="%{x} | %{y:.1f}% pred. change<extra></extra>"
    ))

    fig.add_trace(go.Bar(
        x=data["year"],
        y=data["co2_emissions"].shift(-1),
        name="CO₂ emissions",
        marker_color="blue",
        yaxis="y2",
        opacity=0.2,
        hovertemplate="%{x} | %{y:.0f}M t CO₂ emissions<extra></extra>"
    ))

    fig.update_layout(
        title=f"Real vs. Predicted CO₂ Emissions Change (MAE: {mae*100:.2f}%)",
        xaxis_title="Year",
        yaxis = dict(
            title="CO₂ emissions change (%)",
            range=[-30, 30]
        ),
        yaxis2 = dict(
            title="CO₂ emissions",
            overlaying="y",
            side="right"
        ),
        template="plotly_white"
    )

    return fig