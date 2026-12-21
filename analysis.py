import io
import zipfile
import pandas as pd
import numpy as np

outer = zipfile.ZipFile("orders.zip (1).zip")
inner = zipfile.ZipFile(io.BytesIO(outer.read(outer.namelist()[0])))
orders = pd.read_csv(inner.open(inner.namelist()[0]))
stores = pd.read_csv("stores.csv")
rider = pd.read_csv("cost_rider_by_hour.csv")
experiment = pd.read_csv("experiment_assignment.csv")
# legacy_pos timestamps are UTC, app timestamps are IST
orders["dt_ist"] = pd.NaT
legacy = orders["source_system"] == "legacy_pos"
orders.loc[legacy, "dt_ist"] = (
    pd.to_datetime(orders.loc[legacy, "created_at"], utc=True)
    .dt.tz_convert("Asia/Kolkata").dt.tz_localize(None)
)
orders.loc[~legacy, "dt_ist"] = pd.to_datetime(orders.loc[~legacy, "created_at"])

# clean: no test orders, one row per order_id, delivered only
clean = orders[~orders["is_test"]].sort_values("source_system")
clean = clean.drop_duplicates("order_id", keep="first")
d = clean[clean["status"] == "DELIVERED"].copy()

d["hour"] = d["dt_ist"].dt.hour
d["date"] = d["dt_ist"].dt.date
d["night"] = d["hour"] < 4
d = d.merge(stores, on="store_id", suffixes=("", "_store"))
d = d.merge(rider, on="hour").merge(experiment, on="customer_id", how="left")

# allocate Rs 2,300 store-night cost over that store's night orders
sn = (d[d["night"] & d["night_enabled"]]
      .groupby(["store_id", "date"]).size().rename("sn_orders").reset_index())
d = d.merge(sn, on=["store_id", "date"], how="left")
d["store_cost"] = np.where(d["night"] & d["night_enabled"], 2300 / d["sn_orders"], 0)

d["margin"] = (0.22 * (d["gmv"] - d["discount"]) + d["delivery_fee"]
               - 7 - d["rider_cost_per_order"] - d["store_cost"])

print(d.groupby("night").agg(orders=("order_id", "count"),
      gmv=("gmv", "mean"), margin=("margin", "mean")))
print(d[d["night"]].groupby("experiment_group").agg(
      orders=("order_id", "count"), margin=("margin", "mean")))
print(d[d["night"]].groupby("city_store").agg(
      orders=("order_id", "count"), margin=("margin", "mean")))

# per assigned user, night, post 28 Sep 2026 (includes zero-order users)
post_night = d[(d["dt_ist"] >= "2026-09-28") & d["night"]]
per_user = post_night.groupby(["customer_id", "experiment_group"]).agg(
    orders=("order_id", "count"), margin=("margin", "sum")).reset_index()
full = experiment.merge(per_user, on=["customer_id", "experiment_group"], how="left")
full[["orders", "margin"]] = full[["orders", "margin"]].fillna(0)
print(full.groupby("experiment_group").agg(
    active_rate=("orders", lambda x: (x > 0).mean()),
    orders_per_user=("orders", "mean"),
    margin_per_user=("margin", "mean")))
