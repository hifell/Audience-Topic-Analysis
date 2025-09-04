# %%
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_excel("social_media_dummy.xlsx")
print(df.head())


# %%
# Engagement Rate & Conversion Rate
df["engagement_rate"] = (df["likes"] + df["shares"] + df["comments"]) / df["impressions"] * 100
df["conversion_rate"] = df["link_clicks"] / df["impressions"] * 100

# %%
# Ringkasan per topic
topic_summary = df.groupby("topic").agg({
    "impressions": "mean",
    "engagement_rate": "mean",
    "conversion_rate": "mean"
}).reset_index()

print(topic_summary)

# %%
import plotly.express as px
import ipywidgets as widgets
from IPython.display import display
import pandas as pd

# Dropdown filter untuk pilih topik
topic_dropdown = widgets.Dropdown(
    options=["All"] + list(df['topic'].unique()),
    value="All",
    description='Pilih Topik:',
)

# %%
# Fungsi update grafik
def update_chart(topic):
    if topic == "All":
        dff = df
        summary = topic_summary
    else:
        dff = df[df['topic'] == topic]
        summary = dff.groupby("topic").agg({
            "impressions": "mean",
            "engagement_rate": "mean",
            "conversion_rate": "mean"
        }).reset_index()
    
    # Scatter plot: Impressions vs Engagement Rate
    fig1 = px.scatter(
        dff, x="impressions", y="engagement_rate",
        size="likes", color="topic",
        hover_data=["shares", "comments", "link_clicks", "conversion_rate"],
        title=f"Analisis Engagement (vs Impressions) - {topic}"
    )
    
    # Bar chart: Conversion Rate per Topik
    fig2 = px.bar(
        summary, x="topic", y="conversion_rate", color="topic",
        text=summary["conversion_rate"].round(2),
        title=f"Rata-rata Conversion Rate (Click to Bootcamp) - {topic}"
    )
    fig2.update_traces(textposition="outside")

    fig1.show()
    fig2.show()

# %%
# Tampilkan interaktif
widgets.interact(update_chart, topic=topic_dropdown);


