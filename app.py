import pandas as pd, streamlit as st, geopandas as gpd

st.title("GeoAI Building Intelligence")
gdf = gpd.read_file("outputs/buildings.gpkg")
a, b, c = st.columns(3)
a.metric("Buildings", len(gdf))
b.metric("Valid", int((gdf.validation_status == "valid").sum()))
c.metric("Needs review", int((gdf.validation_status == "review").sum()))
st.bar_chart(gdf.validation_status.value_counts())
st.image("outputs/prediction_examples.png", caption="Image / true mask / prediction")
if gdf.crs is not None:
    pts = gdf.to_crs(gdf.estimate_utm_crs()).centroid.to_crs(4326)
    st.map(pd.DataFrame({"lat": pts.y, "lon": pts.x}))
st.dataframe(gdf.drop(columns="geometry"))
st.download_button("Download CSV", gdf.drop(columns="geometry").to_csv(index=False), "buildings.csv")