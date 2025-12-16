import plotly.graph_objects as go


def price_chart(candles, title="Price"):
    args = dict(
        x=[c["ts"] for c in candles],
        open=[c["open"] for c in candles],
        high=[c["high"] for c in candles],
        low=[c["low"] for c in candles],
        close=[c["close"] for c in candles],
    ) if candles else dict(x=[], open=[], high=[], low=[], close=[])

    fig = go.Figure(data=[go.Candlestick(**args)])
    
    layout_args = dict(title=title, xaxis_rangeslider_visible=False)
    if not candles:
        layout_args["annotations"] = [
            dict(
                text="Waiting for data...",
                xref="paper",
                yref="paper",
                x=0.5,
                y=0.5,
                showarrow=False,
                font=dict(size=20, color="gray")
            )
        ]
        layout_args["xaxis"] = dict(showgrid=True, zeroline=True, showticklabels=False)
        layout_args["yaxis"] = dict(showgrid=True, zeroline=True, showticklabels=False)

    fig.update_layout(**layout_args)
    return fig


    fig.update_layout(title=title, yaxis_title=y_label)
    return fig


def spread_chart(spread, title="Spread"):
    fig = go.Figure(go.Scatter(y=spread, mode="lines", name="Spread"))
    fig.update_layout(title=title)
    return fig


def zscore_chart(zscore, title="Z-Score"):
    fig = go.Figure(go.Scatter(y=zscore, mode="lines", name="Z-Score"))
    fig.add_hline(y=2, line_dash="dash", line_color="red")
    fig.add_hline(y=-2, line_dash="dash", line_color="red")
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    fig.update_layout(title=title)
    fig.update_layout(title=title)
    return fig


def correlation_chart(corr, title="Rolling Correlation"):
    fig = go.Figure(go.Scatter(y=corr, mode="lines", name="Correlation"))
    fig.add_hline(y=1, line_dash="dash", line_color="gray")
    fig.add_hline(y=-1, line_dash="dash", line_color="gray")
    fig.add_hline(y=0, line_dash="dash", line_color="gray")
    fig.update_layout(title=title, yaxis_range=[-1.1, 1.1])
    return fig
